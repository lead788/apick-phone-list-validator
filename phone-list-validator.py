#!/usr/bin/env python3
"""전화번호 목록 검증기 — 전화번호 목록의 형식·회선 유형(모바일·유선)·국가를 점검해 문자 발송 대상 목록을 정리합니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
