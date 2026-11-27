"""dashboard_refresh 后台任务：进度事件、JSON 安全、失败上报。"""
from __future__ import annotations

import json
import time
from datetime import date

import pytest

from prism.scripts import dashboard_refresh as dr


@pytest.fixture(autouse=True)
def _isolate(tmp_path, monkeypatch):
    monkeypatch.setattr(dr, "STATE_PATH", tmp_path / "last.json")
    monkeypatch.setattr(dr, "_job", None)


def _wait(timeout=5):
    t = time.time()
    while time.time() - t < timeout:
        j = dr.status()
        if j and j["status"] != "running":
            return j
        time.sleep(0.02)
    raise AssertionError("job did not finish")


def test_progress_items_and_date_payload_are_json_safe(monkeypatch):
    from prism.scripts import dashboard

    def fake_build(progress=None):
        progress("phase", {"phase": "prices", "label": "拉取公司行情"})
        progress("companies", {"slugs": ["a", "b"]})
        progress("ticker_start", {"slug": "a", "name": "A", "ticker": "US_A"})
        progress("ticker_done", {"slug": "a", "name": "A", "ticker": "US_A", "status": "ok",
                                 "close": 1.0, "date": "2026-11-24"})
        progress("ticker_start", {"slug": "b", "name": "B", "ticker": "TSE_5032"})
        # sidecar price_as_of 是 YAML date —— 曾导致落盘/状态接口 500
        progress("ticker_done", {"slug": "b", "name": "B", "ticker": "TSE_5032", "status": "fallback",
                                 "close": 2.0, "date": date(2026, 11, 1), "error": "unsupported"})

    monkeypatch.setattr(dashboard, "build", fake_build)
    job, started = dr.start()
    assert started
    j = _wait()
    assert j["status"] == "done"
    assert j["total"] == 2 and j["done"] == 2
    assert j["summary"]["ok"] == 1 and j["summary"]["fallback"] == 1
    assert j["items"][1]["date"] == "2026-11-01"
    json.dumps(j)  # 状态接口可序列化
    on_disk = json.loads(dr.STATE_PATH.read_text())
    assert on_disk["status"] == "done"


def test_build_failure_reported(monkeypatch):
    from prism.scripts import dashboard

    def boom(progress=None):
        raise RuntimeError("akshare down")

    monkeypatch.setattr(dashboard, "build", boom)
    dr.start()
    j = _wait()
    assert j["status"] == "failed"
    assert "akshare down" in j["error"]


def test_single_flight(monkeypatch):
    import threading
    from prism.scripts import dashboard
    gate = threading.Event()
    monkeypatch.setattr(dashboard, "build", lambda progress=None: gate.wait(5))
    j1, s1 = dr.start()
    j2, s2 = dr.start()
    assert s1 and not s2 and j1["id"] == j2["id"]
    gate.set()
    _wait()


def test_persisted_running_job_reads_as_interrupted():
    dr.STATE_PATH.write_text(json.dumps({"id": "x", "status": "running", "items": []}))
    assert dr.status()["status"] == "interrupted"
