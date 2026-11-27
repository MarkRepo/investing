"""prism radar（行业雷达）数据层测试。零 LLM、不联网：取数函数一律 monkeypatch。"""
import shutil
import tempfile
from pathlib import Path

import pytest
import yaml

from prism.scripts import radar


@pytest.fixture
def radar_env(monkeypatch):
    tmpdir = Path(tempfile.mkdtemp())
    root = tmpdir / "radar"
    surf_scans = tmpdir / "surf_scans"
    root.mkdir()
    surf_scans.mkdir()
    monkeypatch.setattr("prism.scripts.radar._RADAR_ROOT", root)
    monkeypatch.setattr("prism.scripts.radar._SURF_SCANS", surf_scans)
    yield tmpdir
    shutil.rmtree(tmpdir, ignore_errors=True)


_COPPER = {"slug": "cn-copper", "name": "铜", "market": "CN",
           "archetypes": ["supply_demand"], "etf": {"code": "sh512400", "market": "CN"},
           "prism_topics": [], "surf_themes": ["cn:有色金属"]}


# ---------- Task 1: universe ----------

def test_universe_missing_file_is_empty(radar_env):
    assert radar.read_universe() == {"industries": []}


def test_validate_universe_catches_errors():
    data = {"industries": [
        {"slug": "a", "name": "A", "market": "CN", "archetypes": ["supply_demand"], "etf": None},
        {"slug": "a", "name": "dup", "market": "HK", "archetypes": ["bogus"],
         "etf": {"code": "X", "market": "HK"}},
    ]}
    errs = radar.validate_universe(data)
    assert any("duplicate slug a" in e for e in errs)
    assert any("market HK" in e for e in errs)
    assert any("archetype bogus" in e for e in errs)
    assert any("etf market HK" in e for e in errs)


def test_validate_universe_ok():
    assert radar.validate_universe({"industries": [_COPPER]}) == []


def test_industry_slugs_reads_file(radar_env):
    (radar._RADAR_ROOT / "universe.yaml").write_text(
        yaml.safe_dump({"industries": [_COPPER]}, allow_unicode=True), encoding="utf-8")
    assert radar.industry_slugs() == {"cn-copper"}


# ---------- Task 2: state machine ----------

from datetime import date, datetime  # noqa: E402


@pytest.fixture
def radar_env_with_universe(radar_env):
    (radar._RADAR_ROOT / "universe.yaml").write_text(
        yaml.safe_dump({"industries": [_COPPER]}, allow_unicode=True), encoding="utf-8")
    return radar_env


def test_state_missing_file_is_empty(radar_env):
    assert radar.read_state() == {"candidates": {}}


def test_happy_path_and_history(radar_env_with_universe):
    radar.set_status("cn-copper", "watch", reason="r", driver="d1", today=date(2026, 11, 1))
    radar.set_status("cn-copper", "heating", reason="r", driver="d1", today=date(2026, 11, 8))
    c = radar.read_state()["candidates"]["cn-copper"]
    assert c["status"] == "heating" and c["since"] == "2026-11-08"
    assert [h["to"] for h in c["history"]] == ["watch", "heating"]
    assert c["history"][0]["from"] is None
    log = (radar._RADAR_ROOT / "log.md").read_text(encoding="utf-8")
    assert "cn-copper: watch→heating" in log
    assert "cn-copper: None→watch" in log


def test_illegal_transition(radar_env_with_universe):
    with pytest.raises(ValueError):
        radar.set_status("cn-copper", "promoted", reason="r", driver="d", topic_slug="x")


def test_unknown_status(radar_env_with_universe):
    with pytest.raises(ValueError):
        radar.set_status("cn-copper", "bogus", reason="r", driver="d")


def test_promoted_requires_topic(radar_env_with_universe):
    radar.set_status("cn-copper", "watch", reason="r", driver="d")
    radar.set_status("cn-copper", "heating", reason="r", driver="d")
    with pytest.raises(ValueError):
        radar.set_status("cn-copper", "promoted", reason="r", driver="d")
    c = radar.set_status("cn-copper", "promoted", reason="r", driver="d", topic_slug="cn-copper-topic")
    assert c["topic_slug"] == "cn-copper-topic"


def test_unknown_slug(radar_env_with_universe):
    with pytest.raises(ValueError):
        radar.set_status("nope", "watch", reason="r", driver="d")


def test_revive_same_driver_cooldown(radar_env_with_universe):
    radar.set_status("cn-copper", "watch", reason="r", driver="d1", today=date(2026, 11, 1))
    radar.set_status("cn-copper", "dropped", reason="r", driver="d1", today=date(2026, 11, 1))
    with pytest.raises(ValueError):
        radar.set_status("cn-copper", "watch", reason="r", driver="d1", today=date(2026, 11, 15))
    c = radar.set_status("cn-copper", "watch", reason="r", driver="d2", today=date(2026, 11, 15))
    assert c["status"] == "watch"


def test_revive_same_driver_after_cooldown(radar_env_with_universe):
    radar.set_status("cn-copper", "watch", reason="r", driver="d1", today=date(2026, 11, 1))
    radar.set_status("cn-copper", "dropped", reason="r", driver="d1", today=date(2026, 11, 1))
    c = radar.set_status("cn-copper", "watch", reason="r", driver="d1", today=date(2026, 12, 1))
    assert c["status"] == "watch"


def test_failed_transition_writes_nothing(radar_env_with_universe):
    with pytest.raises(ValueError):
        radar.set_status("cn-copper", "heating", reason="r", driver="d")
    assert radar.read_state() == {"candidates": {}}
    assert not (radar._RADAR_ROOT / "log.md").exists()


# ---------- Task 3: indicators ----------

_IND = {"id": "cu-lme", "industry": "cn-copper", "name": "LME 铜价", "source": "web: lme.com",
        "cadence": "weekly", "heat_rule": "4 周均价创新高", "drop_rule": "跌破 9000 美元"}


def test_indicator_upsert_and_readings(radar_env_with_universe):
    radar.upsert_indicator(dict(_IND))
    radar.record_reading("cu-lme", value=10100.0, as_of="2026-10-30", url="https://a")
    radar.record_reading("cu-lme", value="10,200", as_of="2026-11-06", url="https://b", note="n")
    inds = radar.indicators_for("cn-copper")
    assert len(inds) == 1
    assert [r["as_of"] for r in inds[0]["readings"]] == ["2026-10-30", "2026-11-06"]
    assert inds[0]["readings"][1]["note"] == "n"


def test_indicator_reupsert_keeps_readings(radar_env_with_universe):
    radar.upsert_indicator(dict(_IND))
    radar.record_reading("cu-lme", value=1.0, as_of="2026-10-30", url="https://a")
    radar.upsert_indicator({**_IND, "name": "LME 三月铜"})
    ind = radar.indicators_for("cn-copper")[0]
    assert ind["name"] == "LME 三月铜" and len(ind["readings"]) == 1


def test_indicator_validation(radar_env_with_universe):
    with pytest.raises(ValueError):
        radar.upsert_indicator({**_IND, "industry": "nope"})
    with pytest.raises(ValueError):
        radar.upsert_indicator({**_IND, "cadence": "daily"})
    bad = dict(_IND)
    del bad["drop_rule"]
    with pytest.raises(ValueError):
        radar.upsert_indicator(bad)


def test_reading_requires_url_and_known_id(radar_env_with_universe):
    radar.upsert_indicator(dict(_IND))
    with pytest.raises(ValueError):
        radar.record_reading("cu-lme", value=1.0, as_of="2026-10-30", url="")
    with pytest.raises(KeyError):
        radar.record_reading("nope", value=1.0, as_of="2026-10-30", url="https://a")


# ---------- Task 4: seal gate ----------

D = "2026-11-01"


def test_seal_roundtrip(radar_env):
    p = radar.init_scan(D, "monthly")
    assert (p / "drivers.md").exists()
    (p / "drivers.md").write_text("filled", encoding="utf-8")
    seal = radar.seal_drivers(D)
    assert len(seal["sha256"]) == 64 and seal["sealed_at"]
    radar.verify_seal(D)  # no raise


def test_tampered_drivers_rejected(radar_env):
    p = radar.init_scan(D, "monthly")
    (p / "drivers.md").write_text("filled", encoding="utf-8")
    radar.seal_drivers(D)
    (p / "drivers.md").write_text("filled + 看完行情后补的理由", encoding="utf-8")
    with pytest.raises(radar.SealError):
        radar.verify_seal(D)


def test_unfilled_skeleton_cannot_seal(radar_env):
    radar.init_scan(D, "weekly")
    with pytest.raises(radar.SealError):
        radar.seal_drivers(D)


def test_double_seal_rejected(radar_env):
    p = radar.init_scan(D, "monthly")
    (p / "drivers.md").write_text("filled", encoding="utf-8")
    radar.seal_drivers(D)
    with pytest.raises(radar.SealError):
        radar.seal_drivers(D)


def test_verify_without_seal(radar_env):
    radar.init_scan(D, "monthly")
    with pytest.raises(radar.SealError):
        radar.verify_seal(D)


def test_init_scan_does_not_overwrite(radar_env):
    p = radar.init_scan(D, "monthly")
    (p / "drivers.md").write_text("filled", encoding="utf-8")
    radar.init_scan(D, "monthly")
    assert (p / "drivers.md").read_text(encoding="utf-8") == "filled"


def test_init_scan_bad_kind(radar_env):
    with pytest.raises(ValueError):
        radar.init_scan(D, "daily")


# ---------- Task 5: ETF position ----------

from zoneinfo import ZoneInfo  # noqa: E402


@pytest.fixture
def sealed_scan(radar_env):
    p = radar.init_scan(D, "monthly")
    (p / "drivers.md").write_text("filled", encoding="utf-8")
    radar.seal_drivers(D)
    return D


_AFTER_CLOSE = datetime(2026, 11, 2, 23, 0, tzinfo=ZoneInfo("Asia/Shanghai"))


def test_position_basic(sealed_scan, monkeypatch):
    rows = [(f"2026-01-{i:03d}", 1.0 + i * 0.01) for i in range(250)]  # 1.00 → 3.49
    monkeypatch.setattr(radar, "_fetch_us_etf", lambda c: rows)
    r = radar.etf_position("SOXX", "US", sealed_scan, now=_AFTER_CLOSE)
    assert r["n"] == 250 and r["pos_pct"] == 100.0 and r["ret250"] == 249.0
    assert r["close"] == pytest.approx(3.49) and r["date"] == "2026-01-249"


def test_position_uses_last_250_only(sealed_scan, monkeypatch):
    rows = [("old", 100.0)] * 10 + [(f"d{i:03d}", 1.0) for i in range(250)]
    monkeypatch.setattr(radar, "_fetch_us_etf", lambda c: rows)
    r = radar.etf_position("SOXX", "US", sealed_scan, now=_AFTER_CLOSE)
    assert r["n"] == 250 and r["ret250"] == 0.0 and r["pos_pct"] == 50.0


def test_cn_split_adjusted():
    rows = [("d1", 2.0), ("d2", 2.1), ("d3", 1.05), ("d4", 1.1)]  # d3 为 2:1 折算
    adj = radar._adjust_splits(rows)
    assert adj[0][1] == pytest.approx(1.0) and adj[1][1] == pytest.approx(1.05)
    assert adj[-1][1] == 1.1


def test_cn_position_goes_through_split_adjust(sealed_scan, monkeypatch):
    rows = [(f"d{i:03d}", 2.0) for i in range(100)] + [(f"e{i:03d}", 1.0) for i in range(100)]
    monkeypatch.setattr(radar, "_fetch_cn_etf", lambda c: rows)
    r = radar.etf_position("sh512480", "CN", sealed_scan, now=_AFTER_CLOSE)
    assert r["ret250"] == 0.0  # 折算断崖不算跌幅


def test_short_history_reports_n(sealed_scan, monkeypatch):
    rows = [(f"d{i:03d}", 1.0 + i) for i in range(100)]
    monkeypatch.setattr(radar, "_fetch_us_etf", lambda c: rows)
    r = radar.etf_position("NEW", "US", sealed_scan, now=_AFTER_CLOSE)
    assert r["n"] == 100 and r["ret250"] == 9900.0 and "error" not in r


def test_drops_unclosed_bar(sealed_scan, monkeypatch):
    now = datetime(2026, 11, 2, 10, 0, tzinfo=ZoneInfo("Asia/Shanghai"))
    rows = [("2026-10-30", 1.0), ("2026-11-02", 1.2)]
    monkeypatch.setattr(radar, "_fetch_cn_etf", lambda c: rows)
    r = radar.etf_position("sh512480", "CN", sealed_scan, now=now)
    assert r["date"] == "2026-10-30" and r["n"] == 1


def test_keeps_closed_bar_us(sealed_scan, monkeypatch):
    now = datetime(2026, 11, 2, 17, 0, tzinfo=ZoneInfo("America/New_York"))
    rows = [("2026-10-30", 1.0), ("2026-11-02", 1.2)]
    monkeypatch.setattr(radar, "_fetch_us_etf", lambda c: rows)
    r = radar.etf_position("SOXX", "US", sealed_scan, now=now)
    assert r["date"] == "2026-11-02"


def test_requires_seal(radar_env, monkeypatch):
    monkeypatch.setattr(radar, "_fetch_us_etf", lambda c: [("d", 1.0)])
    with pytest.raises(radar.SealError):
        radar.etf_position("SOXX", "US", D)


def test_fetch_error_returns_error(sealed_scan, monkeypatch):
    def boom(c):
        raise RuntimeError("net down")
    monkeypatch.setattr(radar, "_fetch_us_etf", boom)
    r = radar.etf_position("SOXX", "US", sealed_scan, now=_AFTER_CLOSE)
    assert "net down" in r["error"] and r["code"] == "SOXX"


def test_empty_history_returns_error(sealed_scan, monkeypatch):
    monkeypatch.setattr(radar, "_fetch_us_etf", lambda c: [])
    r = radar.etf_position("SOXX", "US", sealed_scan, now=_AFTER_CLOSE)
    assert "error" in r


def test_bad_market(sealed_scan):
    with pytest.raises(ValueError):
        radar.etf_position("0700", "HK", sealed_scan)


# ---------- Task 6: input freshness ----------

def _write_matrix(radar_env, scan_dir: str, cells: dict):
    d = radar._SURF_SCANS / scan_dir
    d.mkdir(parents=True)
    (d / "matrix.yaml").write_text(
        yaml.safe_dump({"date": scan_dir, "cells": cells}, allow_unicode=True), encoding="utf-8")


def test_surf_latest_scan(sealed_scan, radar_env):
    _write_matrix(radar_env, "2026-09-21", {"too_early": [{"name": "旧"}]})
    _write_matrix(radar_env, "2026-09-22", {"too_early": [{"name": "铜"}, {"name": "存储"}],
                                            "follow": [{"name": "创新药"}],
                                            "speculation": [{"name": "军工"}]})
    r = radar.latest_surf_scan(sealed_scan, today=date(2026, 11, 1))
    assert r["date"] == "2026-09-22" and r["age_days"] == 40 and r["stale"] is True
    assert r["too_early"] == ["铜", "存储"] and r["follow"] == ["创新药"]
    assert r["speculation"] == ["军工"]


def test_surf_fresh(sealed_scan, radar_env):
    _write_matrix(radar_env, "2026-10-25", {})
    r = radar.latest_surf_scan(sealed_scan, today=date(2026, 11, 1))
    assert r["stale"] is False and r["age_days"] == 7


def test_surf_missing_cells(sealed_scan, radar_env):
    _write_matrix(radar_env, "2026-09-22", {})
    r = radar.latest_surf_scan(sealed_scan, today=date(2026, 11, 1))
    assert r["too_early"] == [] and r["follow"] == [] and r["speculation"] == []


def test_surf_no_scans(sealed_scan, radar_env):
    assert radar.latest_surf_scan(sealed_scan) is None


def test_surf_dir_without_matrix_skipped(sealed_scan, radar_env):
    _write_matrix(radar_env, "2026-09-22", {"follow": [{"name": "a"}]})
    (radar._SURF_SCANS / "2026-09-23").mkdir()  # 扫描进行中、尚无 matrix
    (radar._SURF_SCANS / "notes").mkdir()       # 非日期目录
    r = radar.latest_surf_scan(sealed_scan, today=date(2026, 11, 1))
    assert r["date"] == "2026-09-22"


def test_surf_requires_seal(radar_env):
    with pytest.raises(radar.SealError):
        radar.latest_surf_scan(D)


def test_macro_freshness(monkeypatch):
    tm = {"generated": "2026-07-28T09:15:00+00:00",
          "regime": {"rates": {"state": "高位"}, "quadrant": "过热"},
          "holdings": [{"slug": "x"}]}
    monkeypatch.setattr("prism.scripts.macro_registry.read_transmission_map", lambda s, v: tm)
    r = radar.macro_freshness(today=date(2026, 11, 1))
    assert r["age_days"] == 96 and r["stale"] is True
    assert r["regime"]["quadrant"] == "过热" and "holdings" not in r["regime"]


def test_macro_fresh(monkeypatch):
    tm = {"generated": "2026-10-20T00:00:00+00:00", "regime": {}}
    monkeypatch.setattr("prism.scripts.macro_registry.read_transmission_map", lambda s, v: tm)
    assert radar.macro_freshness(today=date(2026, 11, 1))["stale"] is False


def test_macro_missing(monkeypatch):
    monkeypatch.setattr("prism.scripts.macro_registry.read_transmission_map", lambda s, v: {})
    r = radar.macro_freshness()
    assert r["stale"] is True and "error" in r


# ---------- Task 7: scores validator ----------

def _item(score=3, evidence="https://e", proxy=False):
    return {"score": score, "evidence": evidence, "proxy": proxy}


def _scored(slug="cn-copper", total=None, counter="铜价已在高位"):
    items = {k: _item() for k in radar.SCORE_ITEMS}
    return {"slug": slug, "status": "scored", "items": items,
            "total": 18 if total is None else total, "counter_evidence": counter}


_COPPER2 = {**_COPPER, "slug": "us-uranium", "name": "铀", "market": "US",
            "etf": {"code": "URA", "market": "US"}}


@pytest.fixture
def two_industries(radar_env):
    (radar._RADAR_ROOT / "universe.yaml").write_text(
        yaml.safe_dump({"industries": [_COPPER, _COPPER2]}, allow_unicode=True), encoding="utf-8")
    return radar_env


def _ok_scores():
    return {"scan_date": D,
            "industries": [_scored(),
                           {"slug": "us-uranium", "status": "vetoed", "veto": "priced_in",
                            "reason": "URA ret250 160%"}],
            "top5": ["cn-copper"], "dropped": [], "dropped_none_reason": "首期无在册候选"}


def test_scores_ok(two_industries):
    assert radar.validate_scores(_ok_scores()) == []


def test_scores_unknown_slug(two_industries):
    s = _ok_scores()
    s["industries"].append({"slug": "nope", "status": "not_evaluated"})
    assert any("nope" in e for e in radar.validate_scores(s))


def test_scores_bad_status(two_industries):
    s = _ok_scores()
    s["industries"][0]["status"] = "maybe"
    assert any("status" in e for e in radar.validate_scores(s))


def test_scores_veto_needs_valid_code_and_reason(two_industries):
    s = _ok_scores()
    s["industries"][1]["veto"] = "too_expensive"
    s["industries"][1]["reason"] = ""
    errs = radar.validate_scores(s)
    assert any("veto too_expensive" in e for e in errs)
    assert any("us-uranium: vetoed without reason" in e for e in errs)


def test_scores_missing_item(two_industries):
    s = _ok_scores()
    del s["industries"][0]["items"]["catalyst"]
    assert any("missing items" in e and "catalyst" in e for e in radar.validate_scores(s))


def test_scores_out_of_range(two_industries):
    s = _ok_scores()
    s["industries"][0]["items"]["macro"]["score"] = 6
    assert any("macro score 6" in e for e in radar.validate_scores(s))


def test_scores_positive_needs_evidence(two_industries):
    s = _ok_scores()
    s["industries"][0]["items"]["elasticity"]["evidence"] = ""
    assert any("elasticity" in e and "evidence" in e for e in radar.validate_scores(s))


def test_scores_zero_without_evidence_ok(two_industries):
    s = _ok_scores()
    s["industries"][0]["items"]["elasticity"] = _item(score=0, evidence="")
    s["industries"][0]["total"] = 15
    assert radar.validate_scores(s) == []


def test_scores_total_mismatch(two_industries):
    s = _ok_scores()
    s["industries"][0]["total"] = 20
    assert any("total 20" in e for e in radar.validate_scores(s))


def test_scores_top5_needs_scored_and_counter(two_industries):
    s = _ok_scores()
    s["industries"][0]["counter_evidence"] = ""
    s["top5"] = ["cn-copper", "us-uranium"]
    errs = radar.validate_scores(s)
    assert any("cn-copper" in e and "counter_evidence" in e for e in errs)
    assert any("us-uranium" in e and "not scored" in e for e in errs)


def test_scores_top5_max_five(two_industries):
    s = _ok_scores()
    s["top5"] = ["cn-copper"] * 6
    assert any("top5" in e for e in radar.validate_scores(s))


def test_scores_dropped_empty_needs_reason(two_industries):
    s = _ok_scores()
    del s["dropped_none_reason"]
    assert any("dropped_none_reason" in e for e in radar.validate_scores(s))


def test_top_n(two_industries):
    s = _ok_scores()
    s["industries"].append({**_scored(slug="us-uranium", total=12)})
    s["industries"][2]["items"] = {k: _item(score=2) for k in radar.SCORE_ITEMS}
    assert radar.top_n(s, 5) == ["cn-copper", "us-uranium"]
    assert radar.top_n(s, 1) == ["cn-copper"]


# ---------- Final review fixes ----------

def test_us_fetch_does_not_write_shared_db(monkeypatch):
    """美股 ETF 取数不得 upsert 共享 quotes_daily（盘中半成品 bar 会污染 /prices 页面）。"""
    from types import SimpleNamespace
    import app.io.adapters as adapters
    import app.io.quotes as quotes_io

    calls = {}

    def fake_fetch_daily(ticker, market, start, end):
        calls["args"] = (ticker, market, start, end)
        return [SimpleNamespace(date="2026-10-29", close=10.0),
                SimpleNamespace(date="2026-10-30", close=11.0)]

    monkeypatch.setattr(adapters, "get_adapter", lambda m: SimpleNamespace(fetch_daily=fake_fetch_daily))

    def no_write(*a, **k):
        raise AssertionError("radar must not write quotes_daily")
    monkeypatch.setattr(quotes_io, "upsert", no_write)
    monkeypatch.setattr("scripts.fetch_quotes_eod.run_for_ticker", no_write, raising=False)

    rows = radar._fetch_us_etf("SOXX")
    assert rows == [("2026-10-29", 10.0), ("2026-10-30", 11.0)]
    assert calls["args"][:2] == ("SOXX", "US")
    assert (calls["args"][3] - calls["args"][2]).days >= 365  # 至少覆盖 250 个交易日


# ---------- web 视图数据 ----------

def _seed_scan(radar_env):
    (radar._RADAR_ROOT / "universe.yaml").write_text(
        yaml.safe_dump({"industries": [_COPPER, _COPPER2]}, allow_unicode=True), encoding="utf-8")
    p = radar.init_scan(D, "monthly")
    (p / "drivers.md").write_text("# drivers\n| a | b |\n|---|---|\n| 1 | 2 |\n", encoding="utf-8")
    radar.seal_drivers(D)
    s = _ok_scores()
    (p / "scores.yaml").write_text(yaml.safe_dump(s, allow_unicode=True), encoding="utf-8")
    (p / "report.md").write_text("# report\n本期结论", encoding="utf-8")
    radar.set_status("cn-copper", "watch", reason="top5", driver="d1", today=date(2026, 11, 1))
    radar.upsert_indicator(dict(_IND))
    radar.record_reading("cu-lme", value=10100.0, as_of="2026-10-30", url="https://a")


def test_list_scans_newest_first(radar_env):
    radar.init_scan("2026-10-01", "monthly")
    radar.init_scan("2026-11-01", "weekly")
    (radar._RADAR_ROOT / "scans" / "junk").mkdir()
    assert radar.list_scans() == ["2026-11-01", "2026-10-01"]


def test_view_model_full(radar_env):
    _seed_scan(radar_env)
    vm = radar.view_model()
    assert vm["scan_date"] == D and vm["scans"] == [D]
    assert vm["sealed"]["sha256"]
    assert vm["board"]["watch"][0]["slug"] == "cn-copper"
    assert vm["board"]["watch"][0]["name"] == "铜"
    assert vm["board"]["watch"][0]["total"] == 18
    assert vm["board"]["watch"][0]["indicators"][0]["latest"]["value"] == 10100.0
    assert [t["slug"] for t in vm["top5"]] == ["cn-copper"]
    assert vm["vetoed"][0]["slug"] == "us-uranium"
    assert vm["counts"] == {"scored": 1, "vetoed": 1, "not_evaluated": 0}
    assert "本期结论" in vm["report_md"] and "| 1 | 2 |" in vm["drivers_md"]
    assert "cn-copper: None→watch" in vm["log_md"]


def test_view_model_empty(radar_env):
    vm = radar.view_model()
    assert vm["scan_date"] is None and vm["board"]["watch"] == [] and vm["top5"] == []


def test_view_model_unknown_scan(radar_env):
    _seed_scan(radar_env)
    with pytest.raises(KeyError):
        radar.view_model("1999-01-01")
