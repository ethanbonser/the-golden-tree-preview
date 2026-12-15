#!/usr/bin/env python3
"""Minimal-token Fireworks AI coding CLI helper."""

import argparse
import os
import sys
from pathlib import Path
from openai import OpenAI

BASE_URL = "https://api.fireworks.ai/inference/v1"
DEFAULT_MODEL = "accounts/fireworks/models/deepseek-v4p1-flash"
SYSTEM_PROMPT = (
    "Return only the minimal code change or unified diff. "
    "No prose, no explanations, no unchanged lines."
)


def get_api_key() -> str:
    """Return FIREWORKS_API_KEY from env or Windows User Registry."""
    key = os.environ.get("FIREWORKS_API_KEY")
    if key:
        return key
    if sys.platform == "win32":
        import winreg

        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as reg:
                val, _ = winreg.QueryValueEx(reg, "FIREWORKS_API_KEY")
                if val:
                    return val
        except OSError:
            pass
    raise SystemExit("FIREWORKS_API_KEY is not set.")


def read_slice(file_path: str | None, line_range: str | None) -> str:
    """Read only the requested line slice from a file or stdin ('-')."""
    if not file_path:
        return ""
    if file_path == "-":
        return sys.stdin.read().strip()
    lines = Path(file_path).read_text(encoding="utf-8").splitlines()
    if line_range:
        start_s, end_s = line_range.split(":", 1)
        start = max(1, int(start_s)) - 1
        end = int(end_s)
        lines = lines[start:end]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Minimal-token Fireworks AI coding helper")
    parser.add_argument("task", help="Short coding instruction")
    parser.add_argument("-f", "--file", help="Path to source file")
    parser.add_argument("-l", "--lines", help="1-based line slice START:END (e.g. 10:45)")
    parser.add_argument("-m", "--model", default=DEFAULT_MODEL, help="Fireworks model ID")
    parser.add_argument("--max-tokens", type=int, default=400, help="Max output tokens (default: 400)")
    parser.add_argument("--usage", action="store_true", help="Print token usage to stderr")
    args = parser.parse_args()

    code_slice = read_slice(args.file, args.lines)
    user_content = f"{args.task}\n```\n{code_slice}\n```" if code_slice else args.task

    client = OpenAI(base_url=BASE_URL, api_key=get_api_key())
    resp = client.chat.completions.create(
        model=args.model,
        temperature=0,
        max_tokens=args.max_tokens,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_content},
        ],
    )
    print(resp.choices[0].message.content or "")
    if args.usage and resp.usage:
        u = resp.usage
        print(
            f"[tokens] prompt={u.prompt_tokens} completion={u.completion_tokens} total={u.total_tokens}",
            file=sys.stderr,
        )


if __name__ == "__main__":
    main()
