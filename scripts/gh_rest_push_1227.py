# -*- coding: utf-8 -*-
"""当 github.com:443 不可达时，用 GitHub Git Data API 把本地两次提交（源码 + Pages）推到 origin/main。"""
import base64
import subprocess
import sys
from pathlib import Path

import gh_rest_sync as g

ROOT = Path(__file__).resolve().parents[1]
OWNER, REPO = g.OWNER, g.REPO


def local(cmd):
    return subprocess.check_output(cmd, cwd=str(ROOT))


def push_commit(sha, message_file):
    message = (ROOT / message_file).read_text(encoding='utf-8')
    ref = g.api('GET', f'/repos/{OWNER}/{REPO}/git/ref/heads/main')
    base_sha = ref['object']['sha']
    if base_sha == sha:
        print('already at', sha)
        return
    base_commit = g.api('GET', f'/repos/{OWNER}/{REPO}/git/commits/{base_sha}')
    base_tree = base_commit['tree']['sha']
    rows = local(['git', '-c', 'core.quotePath=false', 'diff-tree', '-r', '--no-commit-id', '--name-status', sha]).decode('utf-8').splitlines()
    tree_items = []
    for row in rows:
        status, path = row.split('\t', 1)
        path = path.strip('"')
        if status.startswith('D'):
            tree_items.append({'path': path, 'mode': '100644', 'type': 'blob', 'sha': None})
        else:
            content = local(['git', 'show', f'{sha}:{path}'])
            blob = g.api('POST', f'/repos/{OWNER}/{REPO}/git/blobs', {
                'content': base64.b64encode(content).decode('ascii'),
                'encoding': 'base64',
            })
            tree_items.append({'path': path, 'mode': '100644', 'type': 'blob', 'sha': blob['sha']})
        print(' ', status, path)
    tree = g.api('POST', f'/repos/{OWNER}/{REPO}/git/trees', {
        'base_tree': base_tree, 'tree': tree_items,
    })
    commit = g.api('POST', f'/repos/{OWNER}/{REPO}/git/commits', {
        'message': message, 'tree': tree['sha'], 'parents': [base_sha],
    })
    g.api('PATCH', f'/repos/{OWNER}/{REPO}/git/refs/heads/main', {
        'sha': commit['sha'], 'force': False,
    })
    print('PUSHED', sha, '->', commit['sha'])


if __name__ == '__main__':
    shas = [sys.argv[1], sys.argv[2]]
    msgs = ['.workbuddy/tmp_commit_src_1227.txt', '.workbuddy/tmp_commit_pages_1227.txt']
    for sha, msg in zip(shas, msgs):
        push_commit(sha, msg)
