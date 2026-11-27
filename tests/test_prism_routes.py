"""Smoke tests for /prism routes."""
from __future__ import annotations

import shutil
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

VARIANT = "sonnet"


@pytest.fixture
def prism_client(tmp_path, monkeypatch):
    """App client with isolated prism dir and minimal topic fixture."""
    repo = Path(__file__).resolve().parent.parent

    # Copy templates so Jinja2 can render
    shutil.copytree(repo / "app" / "templates", tmp_path / "app_templates")

    from app import config as cfg
    monkeypatch.setattr(cfg, "BASE_PATH", tmp_path)
    monkeypatch.setattr(cfg, "APP_TEMPLATES_DIR", tmp_path / "app_templates")
    monkeypatch.setattr(cfg, "STATIC_DIR", tmp_path / "static")
    monkeypatch.setattr(cfg, "PRISM_DIR", tmp_path / "prism")

    # Patch other dirs so home route doesn't crash
    # ARENAS_DIR 已从 app.config 移除（2026-05 之前的某次重构）—— 不再 patch
    for name in ("companies", "industries", "watchlist", "macro", "data", "static"):
        (tmp_path / name).mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(cfg, "COMPANIES_DIR", tmp_path / "companies")
    monkeypatch.setattr(cfg, "INDUSTRIES_DIR", tmp_path / "industries")
    monkeypatch.setattr(cfg, "WATCHLIST_DIR", tmp_path / "watchlist")
    monkeypatch.setattr(cfg, "MACRO_DIR", tmp_path / "macro")
    monkeypatch.setattr(cfg, "DATA_DIR", tmp_path / "data")
    monkeypatch.setattr(cfg, "FINANCIALS_DB", tmp_path / "data" / "financials.db")
    (tmp_path / "portfolio").mkdir(parents=True, exist_ok=True)
    (tmp_path / "portfolio" / "rules.md").write_text("# r\n")
    monkeypatch.setattr(cfg, "PORTFOLIO_DIR", tmp_path / "portfolio")
    (tmp_path / "journal" / "decisions").mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(cfg, "JOURNAL_DIR", tmp_path / "journal")
    monkeypatch.setattr(cfg, "CONTROLLED_VOCAB_DIR", repo / "controlled-vocab")

    # Patch prism scripts to use tmp_path
    import prism.scripts.topic as t
    import prism.scripts.manifest as m
    import prism.scripts.outputs as o
    monkeypatch.setattr(t, "PRISM_ROOT", tmp_path / "prism")
    monkeypatch.setattr(m, "_PRISM_ROOT", tmp_path / "prism")
    monkeypatch.setattr(o, "_PRISM_ROOT", tmp_path / "prism")

    # Create a fixture topic（industry 类型不需要 ticker）
    prism_topics = tmp_path / "prism" / "topics"
    prism_topics.mkdir(parents=True)
    t.create_topic("cn-pet", "中国宠物行业", "industry", "宠物投资机会", "CN", "deep", VARIANT)
    m.create_manifest("cn-pet", VARIANT)

    from main import app
    return TestClient(app)


def test_prism_index_200(prism_client):
    r = prism_client.get("/prism")
    assert r.status_code == 200
    assert "中国宠物行业" in r.text


def test_prism_detail_200(prism_client):
    r = prism_client.get("/prism/cn-pet")
    assert r.status_code == 200
    assert "cn-pet" in r.text


def test_prism_detail_404_for_unknown(prism_client):
    r = prism_client.get("/prism/does-not-exist")
    assert r.status_code == 404


def test_prism_output_404_before_generated(prism_client):
    # 路由 schema: /prism/{slug}/{variant}/{output_key}
    r = prism_client.get(f"/prism/cn-pet/{VARIANT}/01_business_panorama")
    assert r.status_code == 404


def test_prism_output_200_after_file_written(prism_client, tmp_path):
    out_path = tmp_path / "prism" / "topics" / "cn-pet" / VARIANT / "outputs" / "01_business_panorama.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("# 商业全景\n\n内容。", encoding="utf-8")
    r = prism_client.get(f"/prism/cn-pet/{VARIANT}/01_business_panorama")
    assert r.status_code == 200
    assert "商业全景" in r.text


def test_prism_checkup_200(prism_client):
    # 体检 tab：observability 被动诊断页（catch-all /{output_key} 不抢此路由）
    r = prism_client.get(f"/prism/cn-pet/{VARIANT}/checkup")
    assert r.status_code == 200
    assert "体检" in r.text
    assert "复核旗" in r.text


def test_prism_checkup_404_for_unknown(prism_client):
    r = prism_client.get(f"/prism/does-not-exist/{VARIANT}/checkup")
    assert r.status_code == 404


def test_detail_page_links_checkup_tab(prism_client):
    # 读者向页 tab 组里应有「体检」链接
    r = prism_client.get(f"/prism/cn-pet/{VARIANT}")
    assert r.status_code == 200
    assert f"/prism/cn-pet/{VARIANT}/checkup" in r.text


def test_prism_radar_page_empty_200(prism_client, tmp_path, monkeypatch):
    """/prism/radar 必须在 /{slug} 通配之前注册；无数据时也要能打开。"""
    import prism.scripts.radar as radar
    monkeypatch.setattr(radar, "_RADAR_ROOT", tmp_path / "prism" / "radar")
    r = prism_client.get("/prism/radar")
    assert r.status_code == 200
    assert "行业雷达" in r.text and "还没有扫描" in r.text


def test_prism_radar_page_with_scan(prism_client, tmp_path, monkeypatch):
    import yaml
    import prism.scripts.radar as radar
    monkeypatch.setattr(radar, "_RADAR_ROOT", tmp_path / "prism" / "radar")
    (radar._RADAR_ROOT).mkdir(parents=True)
    (radar._RADAR_ROOT / "universe.yaml").write_text(yaml.safe_dump({"industries": [
        {"slug": "cn-copper", "name": "铜", "market": "CN", "archetypes": ["supply_demand"], "etf": None}]},
        allow_unicode=True), encoding="utf-8")
    p = radar.init_scan("2026-11-01", "monthly")
    (p / "drivers.md").write_text("filled", encoding="utf-8")
    radar.seal_drivers("2026-11-01")
    (p / "report.md").write_text("# r\n本期不立项", encoding="utf-8")
    radar.set_status("cn-copper", "watch", reason="top5", driver="d1")
    r = prism_client.get("/prism/radar")
    assert r.status_code == 200
    assert "铜" in r.text and "本期不立项" in r.text and "2026-11-01" in r.text
    assert prism_client.get("/prism/radar?scan=1999-01-01").status_code == 404
