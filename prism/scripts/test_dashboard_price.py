"""仪表盘行情抓取回归：sidecar ticker 的前缀 ≠ adapter 认的 market。

背景（2026-11-23）：GPCR 的 sidecar 写 `ticker: GPCR`（无市场前缀），
`_resolve_ticker` 旧实现把 market 拆成 ""，`get_adapter("")` 落进 akshare
分支报 "unsupported market ''"，异常被吞 → 仪表盘静默回落到 sidecar 里
冻结的 current_price（$20.00），而真实收盘已是 $16.13。

同族问题：sidecar 写 `NYSE_IONQ` / `NASDAQ_AXTI` 时 market 传 "NYSE"/"NASDAQ"，
同样落进 akshare 分支。
"""
from prism.scripts import dashboard


def test_bare_ticker_maps_to_us():
    assert dashboard._resolve_ticker("GPCR") == ("US", "GPCR")


def test_canonical_prefixes_pass_through():
    assert dashboard._resolve_ticker("US_SPCX") == ("US", "SPCX")
    assert dashboard._resolve_ticker("HKEX_06880") == ("HKEX", "06880")
    assert dashboard._resolve_ticker("SSE_600519") == ("SSE", "600519")
    assert dashboard._resolve_ticker("SZSE_300450") == ("SZSE", "300450")


def test_exchange_prefixes_normalise_to_us_adapter_market():
    assert dashboard._resolve_ticker("NYSE_IONQ") == ("US", "IONQ")
    assert dashboard._resolve_ticker("NASDAQ_AXTI") == ("US", "AXTI")
    assert dashboard._resolve_ticker("AMEX_XXX") == ("US", "XXX")


def test_sehk_alias_normalises_to_hkex():
    assert dashboard._resolve_ticker("SEHK_00700") == ("HKEX", "00700")


def test_tse_left_untouched_because_adapter_has_no_tse():
    # TSE 走 yfinance 需要 ".T" 后缀，adapter 尚未支持；保持原样而不是
    # 悄悄改坏 code，由调用方把失败原因显示出来。
    assert dashboard._resolve_ticker("TSE_5253") == ("TSE", "5253")


def test_price_picks_value_from_gpcr_buy_box():
    # 11-13 的 $20.00 只是快照；真实 11-20 收盘 $16.13 已跌进强买区。
    buy_box = {
        "strong_buy_max": 19.9, "accumulate_min": 19.9, "accumulate_max": 22.7,
        "hold_min": 22.7, "hold_max": 24.4,
    }
    assert dashboard._locate_zone(20.0, buy_box) == "accumulate"
    assert dashboard._locate_zone(16.13, buy_box) == "strong_buy"


def test_fetch_price_reports_error_when_market_unknown(monkeypatch):
    """无法判定市场时不要静默吞掉 —— 原因要带回渲染层。

    库里若已有旧行，价可以照用，但 error 必须非空，让 _price_warning 说明
    「这是库内旧价、本次抓取失败」。
    """
    monkeypatch.setattr(dashboard, "_resolve_ticker", lambda t: ("", t))
    out = dashboard._fetch_price("GPCR")
    assert "市场" in (out.get("error") or "")
    row = {
        "price_source": "db" if out.get("close") else "sidecar",
        "price_error": out["error"],
        "price_date": out.get("date"),
    }
    assert dashboard._price_warning(row)


def test_no_warning_when_price_is_fresh_from_db():
    row = {"price_source": "db", "price_error": "", "price_date": "2026-11-20"}
    assert dashboard._price_warning(row) == ""
