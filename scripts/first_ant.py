#!/usr/bin/env python3
"""Antverse Phase 1｜最初の一匹を放つ（手動実行のテスト投稿）

GitHub Actions の Secrets から BSKY_HANDLE と BSKY_APP_PASSWORD を受け取り、
青空（Bluesky）に一回だけ投稿する。返信・フォロー・いいねはしない。
"""
import datetime
import json
import os
import sys
import urllib.request

PDS = "https://bsky.social"


def call(path, body, token=None):
    req = urllib.request.Request(
        f"{PDS}/xrpc/{path}",
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json",
                 **({"Authorization": f"Bearer {token}"} if token else {})},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    handle = os.environ.get("BSKY_HANDLE", "").strip()
    password = os.environ.get("BSKY_APP_PASSWORD", "").strip()
    text = os.environ.get("POST_TEXT", "").strip()
    dry = os.environ.get("DRY_RUN", "true").lower() == "true"
    if not handle or not password:
        sys.exit("Secrets（BSKY_HANDLE / BSKY_APP_PASSWORD）が見つかりません。")
    if not text:
        sys.exit("投稿文が空です。")
    if len(text) > 300:
        sys.exit(f"投稿文が長すぎます（{len(text)}字、上限300字）。")

    session = call("com.atproto.server.createSession",
                   {"identifier": handle, "password": password})
    print("ログインできました：", session["handle"])

    if dry:
        print("DRY_RUN のため投稿はしません。投稿予定の文：")
        print(text)
        return

    record = {
        "$type": "app.bsky.feed.post",
        "text": text,
        "langs": ["ja"],
        "createdAt": datetime.datetime.now(datetime.timezone.utc)
                     .isoformat().replace("+00:00", "Z"),
    }
    res = call("com.atproto.repo.createRecord",
               {"repo": session["did"], "collection": "app.bsky.feed.post",
                "record": record},
               token=session["accessJwt"])
    rkey = res["uri"].rsplit("/", 1)[-1]
    print("投稿しました：", f"https://bsky.app/profile/{session['handle']}/post/{rkey}")


if __name__ == "__main__":
    main()
