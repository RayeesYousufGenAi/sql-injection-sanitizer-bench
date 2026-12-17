"""Evaluates SQL queries for parameterized placeholders vs unsafe string interpolation."""

from __future__ import annotations

import re


def audit_sql_parameterization(code_snippet: str) -> dict:
    unsafe_patterns = (
        re.compile(r"f[\"']\s*(SELECT|INSERT|UPDATE|DELETE)\b.*\{", re.IGNORECASE),
        re.compile(r"[\"']\s*(SELECT|INSERT|UPDATE|DELETE)\b.*[\"']\s*%", re.IGNORECASE),
        re.compile(r"\+\s*\w+"),
    )
    is_unsafe = any(p.search(code_snippet) for p in unsafe_patterns)
    uses_params = bool(re.search(r"(\?|%s|\$\d+)", code_snippet))
    return {"safe": not is_unsafe and uses_params, "uses_parameters": uses_params, "unsafe_interpolation": is_unsafe}
