# -*- coding: utf-8 -*-
"""Scope evidence：HEAD 未移动（无 commit）、slide_images/ 未被本次改动触碰。"""
import os
import subprocess
import time

BASE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(BASE, "..", "..", ".."))


def fmt(ts):
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(ts))


def git(*args):
    try:
        out = subprocess.check_output(["git"] + list(args), cwd=REPO, stderr=subprocess.STDOUT)
        return out.decode("utf-8", "replace").strip()
    except Exception as e:
        return "<error: %s>" % e


def newest(root):
    best = (0.0, "")
    n = 0
    for dp, dn, fn in os.walk(root):
        for f in fn:
            p = os.path.join(dp, f)
            try:
                m = os.path.getmtime(p)
            except OSError:
                continue
            n += 1
            if m > best[0]:
                best = (m, os.path.relpath(p, BASE))
    return best, n


print("HEAD        :", git("log", "-1", "--format=%H %s"))
print("origin/main :", git("log", "-1", "--format=%H %s", "origin/main"))
print("branch line :", git("status", "-sb").splitlines()[0])

best, n = newest(os.path.join(BASE, "slide_images"))
print("slide_images: files=%d newest_mtime=%s (%s)" % (n, fmt(best[0]), best[1]))

for f in ["02_知识框架与速查索引.md", "03_MVP_MVVM_MVI_专题.md", "05_考点问答全集.md"]:
    p = os.path.join(BASE, f)
    print("%-28s mtime=%s" % (f, fmt(os.path.getmtime(p))))

print("now         :", fmt(time.time()))
