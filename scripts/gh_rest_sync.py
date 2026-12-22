#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GitHub REST fallback helper for day-news when github.com:443 is blocked but api.github.com works.
Usage:
  python scripts/gh_rest_sync.py fetch <ref> <path> [<path> ...]
  python scripts/gh_rest_sync.py commit <message_file> <path> [<path> ...]
"""
import base64
import json
import os
import subprocess
import sys
import urllib.parse
import urllib.request

import auto_release as ar  # reuse credentials/token helpers in scripts/

OWNER = "EthanLiang21"
REPO = "day-news"
API = "https://api.github.com"


def api(method, endpoint, body=None):
    tok = ar.token_from_git() or ar.TOKEN
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(
        API + endpoint,
        data=data,
        method=method,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": "Bearer " + tok,
            "User-Agent": "day-news-rest-sync",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch(ref, paths):
    for p in paths:
        qp = urllib.parse.quote(p, safe="/")
        obj = api("GET", f"/repos/{OWNER}/{REPO}/contents/{qp}?ref={ref}")
        raw = base64.b64decode(obj["content"])
        os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
        with open(p, "wb") as f:
            f.write(raw)
        print("fetched", p, len(raw))


def commit_from_files(message_file, paths):
    message = open(message_file, encoding="utf-8").read()
    ref = api("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/main")
    base_sha = ref["object"]["sha"]
    base_commit = api("GET", f"/repos/{OWNER}/{REPO}/git/commits/{base_sha}")
    base_tree = base_commit["tree"]["sha"]
    tree_items = []
    for p in paths:
        content = open(p, "rb").read()
        blob = api("POST", f"/repos/{OWNER}/{REPO}/git/blobs", {
            "content": base64.b64encode(content).decode("ascii"),
            "encoding": "base64",
        })
        tree_items.append({"path": p, "mode": "100644", "type": "blob", "sha": blob["sha"]})
        print("blob", p, blob["sha"][:8])
    tree = api("POST", f"/repos/{OWNER}/{REPO}/git/trees", {
        "base_tree": base_tree, "tree": tree_items,
    })
    new_commit = api("POST", f"/repos/{OWNER}/{REPO}/git/commits", {
        "message": message, "tree": tree["sha"], "parents": [base_sha],
    })
    api("PATCH", f"/repos/{OWNER}/{REPO}/git/refs/heads/main", {
        "sha": new_commit["sha"], "force": False,
    })
    print("COMMIT", new_commit["sha"])


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "fetch":
        fetch(sys.argv[2], sys.argv[3:])
    elif mode == "commit":
        commit_from_files(sys.argv[2], sys.argv[3:])
    else:
        raise SystemExit("unknown mode")
