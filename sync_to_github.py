#!/usr/bin/env python3
"""通过 GitHub API 同步创作台文件（适用于 git push 端口不可达时的备用通道）。

用法：
    export GITHUB_TOKEN='你的有 Contents: Read and write 权限的 PAT'
    python3 sync_to_github.py
"""

import base64
import hashlib
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

API = "https://api.github.com"
HERE = os.path.dirname(os.path.abspath(__file__))
GIT = "/Library/Developer/CommandLineTools/usr/bin/git"
if not os.path.exists(GIT):
    GIT = "git"


def repo_slug():
    out = subprocess.check_output([GIT, "remote", "get-url", "origin"], cwd=HERE, text=True).strip()
    path = out.split("github.com/", 1)[-1]
    return path.removesuffix(".git").strip("/")


def api(method, path, token, data=None):
    body = json.dumps(data).encode("utf-8") if data is not None else None
    req = urllib.request.Request(
        API + path,
        data=body,
        method=method,
        headers={
            "Authorization": "Bearer " + token,
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "screenplay-studio-sync",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, json.load(resp)
    except urllib.error.HTTPError as exc:
        return exc.code, json.loads(exc.read().decode("utf-8", errors="replace"))


def main():
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if not token:
        print("请先设置环境变量 GITHUB_TOKEN（需要有 Contents: Read and write 权限的 PAT）", file=sys.stderr)
        sys.exit(1)

    slug = repo_slug()
    tracked = subprocess.check_output([GIT, "ls-files"], cwd=HERE, text=True).splitlines()
    # libs/ 为第三方静态解析库，体积较大且很少变动，单独入库不参与日常同步
    files = [f for f in tracked if not f.startswith("libs/")]
    if not files:
        print("没有可同步的文件", file=sys.stderr)
        sys.exit(1)

    # 用 tree 接口一次取回全部 blob sha，避免读取大文件的完整内容
    st, tree = api("GET", f"/repos/{slug}/git/trees/main?recursive=1", token)
    remote_sha = {e["path"]: e["sha"] for e in tree.get("tree", []) if e.get("type") == "blob"} if st == 200 else {}

    for rel in files:
        full = os.path.join(HERE, rel)
        raw = open(full, "rb").read()
        local_sha = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        if remote_sha.get(rel) == local_sha:
            print(f"已是最新 {rel} ({len(raw)} bytes)")
            continue
        payload = {
            "message": f"同步创作台：{rel}",
            "content": base64.b64encode(raw).decode("ascii"),
            "branch": "main",
        }
        if remote_sha.get(rel):
            payload["sha"] = remote_sha[rel]
        st, result = api("PUT", f"/repos/{slug}/contents/{rel}", token, payload)
        if st not in (200, 201):
            print(f"同步失败 {rel}: {st} {result.get('message')}", file=sys.stderr)
            sys.exit(1)
        print(f"已同步 {rel} -> {result.get('commit', {}).get('html_url', '')}")


if __name__ == "__main__":
    main()
