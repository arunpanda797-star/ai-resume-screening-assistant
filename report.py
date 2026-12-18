"""Serializable screening report helpers."""

from datetime import datetime, timezone
import json

def build_report(filename: str, analysis: dict) -> dict:
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "resume_filename": filename,
        "notice": "Decision-support estimate only. Not a hiring decision or a measure of candidate ability.",
        **analysis,
    }

def report_json(filename: str, analysis: dict) -> str:
    return json.dumps(build_report(filename, analysis), indent=2, ensure_ascii=False)
