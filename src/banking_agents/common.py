import hashlib
import json
from pathlib import Path

MAX_INPUT_BYTES = 1_000_000


class WorkflowError(ValueError):
    """A specific input, definition or capability problem requiring attention."""


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path):
    if path.suffix != ".json" or path.stat().st_size > MAX_INPUT_BYTES:
        raise WorkflowError("Input must be a JSON file no larger than 1 MB")

    def unique_pairs(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise WorkflowError(f"Conflicting duplicate JSON key: {key}")
            result[key] = value
        return result

    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)


def write_json(path: Path, value):
    path.write_text(
        json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8"
    )


def bounded_text(text: str, limit: int = 2000) -> str:
    if len(text) > limit or any(ord(c) < 32 and c not in "\n\t\r" for c in text):
        raise WorkflowError("Text exceeds the permitted length or contains control characters")
    return text
