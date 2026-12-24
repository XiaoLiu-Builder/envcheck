"""Env file parsing and comparison for envcheck. Pure standard library."""
from __future__ import annotations

import re

_PLACEHOLDER_RE = re.compile(
    r"^(changeme|change_me|your[_-]?\w+|xxx+|todo|fixme|<[^>]+>|\*+)$", re.IGNORECASE
)


def parse_env(text: str) -> dict:
    """Parse an env file into keys, plus duplicate keys and malformed lines."""
    keys: dict[str, str] = {}
    duplicates: list[str] = []
    bad_lines: list[dict] = []

    for i, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export "):].strip()
        if "=" not in line:
            bad_lines.append({"line": i, "content": line})
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if not key:
            bad_lines.append({"line": i, "content": line})
            continue
        if key in keys:
            duplicates.append(key)
        keys[key] = value

    return {"keys": keys, "duplicates": duplicates, "bad_lines": bad_lines}


def is_placeholder(value: str) -> bool:
    if value == "":
        return True
    return bool(_PLACEHOLDER_RE.match(value.strip()))


def compare(env: dict[str, str], example: dict[str, str]) -> dict:
    env_keys, ex_keys = set(env), set(example)
    missing = sorted(ex_keys - env_keys)
    extra = sorted(env_keys - ex_keys)
    placeholder = sorted(k for k, v in env.items() if is_placeholder(v))
    return {
        "missing_in_env": missing,
        "extra_in_env": extra,
        "placeholder_or_empty": placeholder,
    }
