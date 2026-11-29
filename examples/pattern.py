#!/usr/bin/env python3
"""Flatten an Instaloader post record for downstream indexing.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"shortcode":"ABC123","date":"2026-02-03","likes":12}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    return {"id": data["shortcode"], "date": data.get("date", ""), "likes": int(data.get("likes", 0))}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
