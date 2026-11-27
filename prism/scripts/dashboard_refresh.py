"""仪表盘「刷新数据」后台任务 —— 单飞（同一时刻只跑一个）+ 逐只进度。

以前 ``GET /prism/dashboard?refresh=true`` 在请求里同步跑 ``build()``：浏览器
一直转圈，结束后只给一张新页面，哪只票抓失败、是不是回落了快照都看不出来。

现在：
- ``start()`` 起一个守护线程跑 ``dashboard.build(progress=...)``，立即返回；
  任务在服务进程里跑，与浏览器是否切走/关闭标签页无关。
- ``status()`` 返回当前（或上一次）任务的快照：阶段、进度、每只票的结果。
- 每次状态变化都落盘到 ``prism/state/dashboard_refresh_last.json``，服务重启
  或页面重开后依然能看到上一次的结果摘要。
"""
from __future__ import annotations

import copy
import json
import threading
import time
import traceback
import uuid
from datetime import datetime
from pathlib import Path

PRISM_ROOT = Path(__file__).resolve().parent.parent
STATE_PATH = PRISM_ROOT / "state" / "dashboard_refresh_last.json"

_lock = threading.Lock()
_job: dict | None = None


def _now() -> str:
    return datetime.now().isoformat(timespec="seconds")


def _persist(job: dict) -> None:
    try:
        STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
        tmp = STATE_PATH.with_suffix(".tmp")
        tmp.write_text(json.dumps(job, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
        tmp.replace(STATE_PATH)
    except Exception:  # noqa: BLE001 — 落盘失败绝不能打断刷新任务本身
        pass


def _load_persisted() -> dict | None:
    try:
        job = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if job.get("status") == "running":
        # 进程重启前没跑完的任务：线程已不在，标成中断，避免前端永远轮询
        job["status"] = "interrupted"
        job["error"] = job.get("error") or "服务重启，任务中断"
    return job


def _summarize(items: list[dict]) -> dict:
    s = {"ok": 0, "uptodate": 0, "fallback": 0, "error": 0, "skipped": 0, "partial": 0}
    for it in items:
        st = it.get("status")
        if st in s:
            s[st] += 1
        if it.get("partial"):
            s["partial"] += 1
    return s


def _on_progress(job_id: str, event: str, payload: dict) -> None:
    try:
        _apply_progress(job_id, event, payload)
    except Exception:  # noqa: BLE001 — 进度上报出错只丢这条进度，不拖垮构建
        traceback.print_exc()


def _apply_progress(job_id: str, event: str, payload: dict) -> None:
    with _lock:
        job = _job
        if not job or job["id"] != job_id:
            return
        if event == "phase":
            job["phase"] = payload.get("phase")
            job["phase_label"] = payload.get("label")
        elif event == "companies":
            job["total"] = len(payload.get("slugs") or [])
            job["items"] = [{"slug": s, "status": "pending"} for s in payload.get("slugs") or []]
        elif event in ("ticker_start", "ticker_done"):
            item = next((it for it in job["items"] if it["slug"] == payload.get("slug")), None)
            if item is None:
                item = {"slug": payload.get("slug")}
                job["items"].append(item)
            if event == "ticker_start":
                item.update(payload, status="running")
                item["_t0"] = time.monotonic()
                job["current"] = payload.get("ticker") or payload.get("slug")
            else:
                t0 = item.pop("_t0", None)
                item.update(payload)
                if t0 is not None:
                    item["elapsed"] = round(time.monotonic() - t0, 1)
                job["done"] = sum(1 for it in job["items"] if it.get("status") not in ("pending", "running"))
                job["summary"] = _summarize(job["items"])
        job["updated_at"] = _now()
        snapshot = _public(job)
    _persist(snapshot)


def _public(job: dict) -> dict:
    """JSON 安全的快照：去掉内部计时字段；date 等对象转成字符串
    （sidecar 的 price_as_of 是 YAML date，曾让落盘与状态接口双双 500）。"""
    out = copy.deepcopy(job)
    out.pop("_t0", None)
    for it in out.get("items", []):
        it.pop("_t0", None)
    return json.loads(json.dumps(out, ensure_ascii=False, default=str))


def _run(job_id: str) -> None:
    from prism.scripts import dashboard

    err = tb = None
    try:
        dashboard.build(progress=lambda e, p: _on_progress(job_id, e, p))
    except Exception as e:  # noqa: BLE001 — 任何失败都要原样带给前端
        err = f"{type(e).__name__}: {e}"
        tb = traceback.format_exc(limit=6)
    with _lock:
        job = _job
        if not job or job["id"] != job_id:
            return
        job["finished_at"] = _now()
        job["duration_s"] = round(time.monotonic() - job.pop("_t0", time.monotonic()), 1)
        job["current"] = None
        if err:
            job["status"] = "failed"
            job["error"] = err
            job["traceback"] = tb
        else:
            job["status"] = "done"
            job["phase"] = "done"
            job["phase_label"] = "完成"
        job["summary"] = _summarize(job.get("items", []))
        snapshot = _public(job)
    _persist(snapshot)


def start() -> tuple[dict, bool]:
    """启动刷新。已有任务在跑则不重复启动。返回 (状态快照, 是否新启动)。"""
    global _job
    with _lock:
        if _job and _job.get("status") == "running":
            return _public(_job), False
        _job = {
            "id": uuid.uuid4().hex[:8],
            "status": "running",
            "started_at": _now(),
            "updated_at": _now(),
            "finished_at": None,
            "phase": "starting",
            "phase_label": "准备中",
            "total": 0,
            "done": 0,
            "current": None,
            "items": [],
            "summary": {},
            "error": None,
            "_t0": time.monotonic(),
        }
        job_id = _job["id"]
        snapshot = _public(_job)
    _persist(snapshot)
    threading.Thread(target=_run, args=(job_id,), name=f"dash-refresh-{job_id}", daemon=True).start()
    return snapshot, True


def status() -> dict | None:
    with _lock:
        if _job:
            return _public(_job)
    return _load_persisted()
