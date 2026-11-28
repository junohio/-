# -*- coding: utf-8 -*-
"""原稿.md の字数の欄を数え直して書き込む。使い方: python3 build/count_script.py"""
import re, os
p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "原稿.md")
t = open(p, encoding="utf-8").read()
total = 0
for m in re.finditer(r"^## (\d+)　[^\n]*\n> 字数：[^\n]*\n(.*?)(?=^## |^---|\Z)", t, re.S | re.M):
    body = "".join(l for l in m.group(2).splitlines() if l.strip() and not l.startswith(">"))
    total += len(re.sub(r"\s", "", body))
def fill(m):
    k = m.group(1)
    sec = re.search(r"^## %s　[^\n]*\n> 字数：[^\n]*\n(.*?)(?=^## |^---|\Z)" % k, t, re.S | re.M)
    body = "".join(l for l in sec.group(1).splitlines() if l.strip() and not l.startswith(">"))
    return "## %s　%s\n> 字数：%d字" % (k, m.group(2), len(re.sub(r"\s", "", body)))
t = re.sub(r"^## (\d+)　([^\n]*)\n> 字数：[^\n]*", fill, t, flags=re.M)
t = re.sub(r"本編で合計 [^ ]+ 字（1分に約200字で約 [^ ]+ 分）",
           "本編で合計 %d 字（1分に約200字で約 %.1f 分、本番の約210字で約 %.1f 分）" % (total, total / 200, total / 210), t)
open(p, "w", encoding="utf-8").write(t)
print("total", total)
