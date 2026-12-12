# -*- coding: utf-8 -*-
"""视频完成后自动跑原生对白 ASR 评审。

只核对 dialogue 内容；不改变视频任务成败。结果写项目 `audio/<unit>_asr_review.json`。
"""
from __future__ import annotations

import json
import subprocess
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

DEFAULT_PYTHON = Path("D:/ArcReel/tools/asr-venv/Scripts/python.exe")
DEFAULT_TOOL = Path("C:/Users/ljk/IdeaProjects/novel.ljk/01-封神榜/90-工具/native_audio_asr_review.py")
DEFAULT_MODEL = Path("D:/ArcReel/tools/asr-models/faster-whisper-medium")


def dialogue_texts(item: Mapping[str, Any] | None) -> list[str]:
    """只取角色对白；旁白 voiceover 不进 ASR。"""
    if not isinstance(item, Mapping):
        return []
    utterances = item.get("utterances")
    if not isinstance(utterances, list):
        return []
    out: list[str] = []
    for utterance in utterances:
        if not isinstance(utterance, Mapping):
            continue
        if utterance.get("kind") != "dialogue":
            continue
        text = utterance.get("text")
        if isinstance(text, str) and text.strip():
            out.append(text.strip())
    return out


def _load_config(project_path: Path) -> dict[str, Any]:
    path = project_path / "audio" / "asr-review.json"
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        value = {}
    return value if isinstance(value, dict) else {}


def review_native_dialogue(
    project_path: Path,
    media_path: Path,
    unit_id: str,
    expected: Sequence[str],
) -> dict[str, Any]:
    """同步执行 ASR；失败返回 status=ERROR，不抛给视频任务。"""
    if not expected:
        return {"status": "native_audio_asr_not_applicable", "native_audio_asr_status": "NOT_APPLICABLE"}
    config = _load_config(project_path)
    python = Path(str(config.get("python") or DEFAULT_PYTHON))
    tool = Path(str(config.get("tool") or DEFAULT_TOOL))
    model = Path(str(config.get("model") or DEFAULT_MODEL))
    out = project_path / "audio" / f"{unit_id}_asr_review.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    if not python.is_file() or not tool.is_file() or not model.is_dir():
        return {
            "status": "native_audio_asr_error",
            "native_audio_asr_status": "ERROR",
            "error": "ASR runtime/tool/model missing",
            "python": str(python),
            "tool": str(tool),
            "model": str(model),
        }
    cmd = [
        str(python), "-I", str(tool),
        "--media", str(media_path),
        "--expected", "||".join(expected),
        "--model", str(model),
        "--language", str(config.get("language") or "zh"),
        "--out", str(out),
    ]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    except Exception as exc:
        return {"status": "native_audio_asr_error", "native_audio_asr_status": "ERROR", "error": str(exc)}
    try:
        result = json.loads(out.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {
            "status": "native_audio_asr_error",
            "native_audio_asr_status": "ERROR",
            "returncode": proc.returncode,
            "stderr": proc.stderr[-1000:],
        }
    return result
