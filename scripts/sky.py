"""Antverse｜青空への配送（Sky Delivery）

返信・フォロー・いいね・DMは扱わない。投稿と、自分の投稿の確認だけ。
"""
import datetime
import json
import urllib.parse
import urllib.request

PDS = "https://bsky.social"


def _req(path, body=None, token=None, method="POST", query=None):
    url = f"{PDS}/xrpc/{path}" + (("?" + urllib.parse.urlencode(query)) if query else "")
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


class Sky:
    def __init__(self, handle, password):
        s = _req("com.atproto.server.createSession", {"identifier": handle, "password": password})
        self.did, self.handle, self.token = s["did"], s["handle"], s["accessJwt"]

    def recent_link_uris(self, limit=50):
        """自分の最近の投稿に付けたリンクカードのURL（二重配送の最後の砦）"""
        res = _req("app.bsky.feed.getAuthorFeed", token=self.token, method="GET",
                   query={"actor": self.did, "limit": limit, "filter": "posts_no_replies"})
        uris = set()
        for f in res.get("feed", []):
            if f.get("reason"):  # リポストは自分の投稿ではないので除外
                continue
            if (f.get("post", {}).get("author", {}) or {}).get("did") != self.did:
                continue
            emb = (f.get("post", {}).get("record", {}) or {}).get("embed") or {}
            ext = emb.get("external") or {}
            if ext.get("uri"):
                uris.add(ext["uri"])
        return uris

    def upload_thumb(self, url):
        """リンクカードの絵（1MB未満の画像だけ）。失敗しても投稿はする"""
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Antverse-delivery"})
            with urllib.request.urlopen(req, timeout=20) as r:
                data, ctype = r.read(1_000_001), r.headers.get("Content-Type", "image/png")
            if len(data) > 1_000_000 or not ctype.startswith("image/"):
                return None
            up = urllib.request.Request(f"{PDS}/xrpc/com.atproto.repo.uploadBlob", data=data, method="POST",
                                        headers={"Content-Type": ctype, "Authorization": f"Bearer {self.token}"})
            with urllib.request.urlopen(up, timeout=30) as r:
                return json.load(r)["blob"]
        except Exception as e:
            print(f"  （カードの絵は付けられませんでした：{e}）")
            return None

    def post(self, text, link=None):
        record = {
            "$type": "app.bsky.feed.post",
            "text": text,
            "langs": ["ja"],
            "createdAt": datetime.datetime.now(datetime.timezone.utc).isoformat().replace("+00:00", "Z"),
        }
        if link:
            record["embed"] = {"$type": "app.bsky.embed.external",
                               "external": {"uri": link["uri"], "title": link["title"][:300],
                                            "description": link.get("description", "")[:300]}}
            thumbs = link.get("thumb") or []
            if isinstance(thumbs, str):
                thumbs = [thumbs]
            for t in thumbs:          # 前から順に試して、最初に付いた絵を使う（1MB超などは次へ）
                blob = self.upload_thumb(t)
                if blob:
                    record["embed"]["external"]["thumb"] = blob
                    break
        res = _req("com.atproto.repo.createRecord",
                   {"repo": self.did, "collection": "app.bsky.feed.post", "record": record},
                   token=self.token)
        return f"https://bsky.app/profile/{self.handle}/post/{res['uri'].rsplit('/', 1)[-1]}"
