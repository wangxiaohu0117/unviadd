#!/usr/bin/env python3
"""向 ai_unvi.php 提交一条学校记录（仅使用标准库）。"""

import argparse
import json
from urllib.request import Request, urlopen
from urllib.parse import urlencode

DEFAULT_URL = "http://xi.jupinzan.com/ai_unvi.php"
REQUIRED = ("cn_name", "en_name", "short_name", "website", "introduce", "brief")
OPTIONAL = ("domain", "full_name")


def submit(url, fields, timeout=30):
    body = urlencode(fields).encode("utf-8")
    req = Request(
        url,
        data=body,
        headers={"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8"},
    )
    with urlopen(req, timeout=timeout) as resp:
        return resp.status, resp.read().decode("utf-8")


def main():
    parser = argparse.ArgumentParser(description="提交学校到 ai_unvi.php")
    parser.add_argument("--url", default=DEFAULT_URL)
    parser.add_argument("--data-json", help="包含字段的 JSON 文件路径")
    parser.add_argument("--cn-name")
    parser.add_argument("--en-name")
    parser.add_argument("--short-name")
    parser.add_argument("--website")
    parser.add_argument("--introduce")
    parser.add_argument("--brief")
    parser.add_argument("--domain")
    parser.add_argument("--full-name")
    parser.add_argument("--timeout", type=int, default=30)
    args = parser.parse_args()

    data = {}
    if args.data_json:
        with open(args.data_json, "r", encoding="utf-8") as f:
            data.update(json.load(f))

    cli = {
        "cn_name": args.cn_name,
        "en_name": args.en_name,
        "short_name": args.short_name,
        "website": args.website,
        "introduce": args.introduce,
        "brief": args.brief,
        "domain": args.domain,
        "full_name": args.full_name,
    }
    for key, value in cli.items():
        if value is not None:
            data[key] = value

    missing = [key for key in REQUIRED if not str(data.get(key, "")).strip()]
    if missing:
        parser.error("缺少必填字段: " + ", ".join(missing))

    print("introduce 字数:", len(data["introduce"]))
    print("brief 字数:", len(data["brief"]))
    status, text = submit(args.url, data, args.timeout)
    print("HTTP", status)
    print(text)


if __name__ == "__main__":
    main()
