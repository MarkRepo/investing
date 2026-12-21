"""决策清单按市场筛选（美股 / A股 / 港股，默认美股）。

- 页面侧：[app/templates/prism/dashboard.html] 客户端市场筛选栏。
- 数据侧：缺 sidecar 的公司也要把 topic.yaml 的 scope.ticker 带进决策清单，
  否则前端无法判断它属于哪个市场。
"""
from pathlib import Path

from prism.scripts import dashboard

TEMPLATE = (Path(__file__).resolve().parents[2]
            / "app" / "templates" / "prism" / "dashboard.html")


def test_missing_sidecar_row_carries_ticker_for_market_filter():
    lines = dashboard._render_decision_table([{
        "slug": "us-novo-nvo", "variant": "v", "display_name": "诺和诺德",
        "ticker": "US_NVO", "missing_sidecar": True,
    }])
    body = next(l for l in lines if l.startswith("| [诺和诺德]"))
    assert "(US_NVO)" in body
    header = next(l for l in lines if l.startswith("| 公司"))
    assert body.count("|") == header.count("|")


def test_template_has_market_filter_defaulting_to_us():
    html = TEMPLATE.read_text(encoding="utf-8")
    assert "mkt-filter" in html
    assert "美股" in html and "A股" in html and "港股" in html
    # 默认市场 = 美股
    assert 'prism-dash-market' in html
    assert '"US"' in html


def test_filter_finds_table_after_sort_rewrites_header():
    """排序脚本先把表头改成「距 Buy 区间 ↕」，筛选脚本不能用整词相等匹配。"""
    html = TEMPLATE.read_text(encoding="utf-8")
    assert 'textContent.trim() === "距 Buy 区间"' not in html
    assert 'th.textContent.indexOf("距 Buy 区间") >= 0' in html
