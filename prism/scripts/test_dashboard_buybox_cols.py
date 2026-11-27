"""决策清单：buy_box 四档价格区间拆成独立列。

需求（2026-11-25）：决策清单要直接列出每只票的买入框四档价格
（强力买入 / 标准买入 / 观望 / 减持上限），而不是只给一个「当前区间」标签。
"""
from prism.scripts import dashboard

BB = {
    "strong_buy_max": 8.5,
    "accumulate_min": 8.5,
    "accumulate_max": 11.1,
    "hold_min": 11.1,
    "hold_max": 14.0,
}

HEADER_CELLS = ["强力", "标准", "观望", "减持"]


def test_four_bands_from_full_box():
    assert dashboard._buy_box_bands(BB) == ["≤ 8.5", "8.5 – 11.1", "11.1 – 14", "> 14"]


def test_integral_prices_have_no_trailing_zeros():
    assert dashboard._buy_box_bands(
        {"strong_buy_max": 2100, "accumulate_min": 2100,
         "accumulate_max": 2400, "hold_min": 2400, "hold_max": 2600}
    )[0] == "≤ 2100"


def test_empty_box_is_four_dashes():
    assert dashboard._buy_box_bands({}) == ["—", "—", "—", "—"]
    assert dashboard._buy_box_bands(None) == ["—", "—", "—", "—"]


def test_open_ended_band_uses_upper_bound_only():
    bands = dashboard._buy_box_bands({"accumulate_max": 12, "hold_max": 20})
    assert bands[0] == "—"           # 无 strong_buy_max
    assert bands[1] == "≤ 12"
    assert bands[2] == "≤ 20"
    assert bands[3] == "> 20"


def test_zone_labels_use_the_four_tier_vocabulary():
    assert dashboard._zone_emoji("strong_buy") == "🟢 强力"
    assert dashboard._zone_emoji("accumulate") == "🔵 标准"
    assert dashboard._zone_emoji("hold") == "🟡 观望"
    assert dashboard._zone_emoji("above_hold") == "🔴 减持"


def _row(**over):
    row = {
        "slug": "us-x", "variant": "v", "display_name": "X Corp", "ticker": "US_X",
        "price": 14.74, "price_source": "db", "price_error": "", "price_partial": False,
        "buy_box": BB, "zone": "above_hold", "zone_label": "🔴 减持",
        "gap_to_buy": "+73%", "position_initial_max": 1.5, "position_tier": "试探",
        "position_full_max": 5, "kill_triggered": [], "upcoming_signposts": [],
        "freshness_days": 0, "freshness_emoji": "🟢", "missing_sidecar": False,
    }
    row.update(over)
    return row


def test_decision_table_has_four_band_columns():
    lines = dashboard._render_decision_table([_row()])
    header = next(l for l in lines if l.startswith("| 公司"))
    cells = [c.strip() for c in header.strip("|").split("|")]
    for name in HEADER_CELLS:
        assert name in cells, f"缺少列 {name}：{header}"
    # 表头与分隔行列数一致
    sep = lines[lines.index(header) + 1]
    assert sep.count("|") == header.count("|")
    body = next(l for l in lines if l.startswith("| [X Corp]"))
    body_cells = [c.strip() for c in body.strip("|").split("|")]
    assert body_cells[header_cells_index(header, "强力")] == "≤ 8.5"
    assert body_cells[header_cells_index(header, "标准")] == "8.5 – 11.1"
    assert body_cells[header_cells_index(header, "观望")] == "11.1 – 14"
    assert body_cells[header_cells_index(header, "减持")] == "> 14"
    # 移除的列不应再出现
    for gone in ("仓位上限", "近期路标"):
        assert gone not in header, f"{gone} 已移除：{header}"


def test_missing_sidecar_row_keeps_column_count():
    lines = dashboard._render_decision_table([{
        "slug": "us-y", "variant": "v", "display_name": "Y Inc",
        "ticker": "", "missing_sidecar": True,
    }])
    header = next(l for l in lines if l.startswith("| 公司"))
    body = next(l for l in lines if l.startswith("| [Y Inc]"))
    assert body.count("|") == header.count("|")


def header_cells_index(header: str, name: str) -> int:
    cells = [c.strip() for c in header.strip("|").split("|")]
    return cells.index(name)


def test_detail_card_buybox_uses_same_bands():
    lines = dashboard._render_company_card(_row())
    text = "\n".join(lines)
    assert "| 🟢 强力买入 | ≤ 8.5 |" in text
    assert "| 🔵 标准买入 | 8.5 – 11.1 |" in text
    assert "| 🟡 观望 | 11.1 – 14 |" in text
    assert "| 🔴 减持 | > 14 |" in text


def test_decision_table_excludes_tse():
    rows = [
        _row(),
        _row(slug="jp-cover-5253", display_name="COVER", ticker="TSE_5253"),
        {"slug": "jp-foo", "variant": "v", "display_name": "JP Foo",
         "ticker": "", "missing_sidecar": True},
    ]
    text = "\n".join(dashboard._render_decision_table(rows))
    assert "[X Corp]" in text
    assert "COVER" not in text
    assert "JP Foo" not in text
