"""Turns data.py into the JSON the game page reads (with pinyin pre-rendered)."""
import html
import json

from data import BANK_BY_AREA, CLOZE, COUNTRIES, READING
from pinyin_util import plain, ruby

THEMES = {
    "sg": dict(mon="🦀", mon_name="Chilli Crab", sky=["#7ec8ff", "#d0f0ff"], ground="#c98b52", grass="#5cb85c",
               decor=["🌴", "🌺", "🌴", "🌸"], land="sg"),
    "cn": dict(mon="🥟", mon_name="Dumpling Slime", sky=["#ffb88c", "#ffe8d0"], ground="#a0522d", grass="#6aa84f",
               decor=["🏮", "🎋", "🏮", "🎋"], land="cn"),
    "kr": dict(mon="🍜", mon_name="Ramyeon Blob", sky=["#9fb8ff", "#e4ebff"], ground="#8d6e63", grass="#7cb342",
               decor=["🌸", "🌸", "🍂", "🌸"], land="kr"),
    "jp": dict(mon="🍙", mon_name="Onigiri Ninja", sky=["#ffc0d9", "#fff0f6"], ground="#795548", grass="#8bc34a",
               decor=["🌸", "⛩️", "🎏", "🌸"], land="jp"),
    "uk": dict(mon="☕", mon_name="Teacup Knight", sky=["#a8b8c8", "#e8eef2"], ground="#6d5c4d", grass="#4caf50",
               decor=["🌹", "🚌", "🌳", "🌹"], land="uk"),
    "fr": dict(mon="🥐", mon_name="Croissant Imp", sky=["#b5a8ff", "#efeaff"], ground="#9c7a54", grass="#66bb6a",
               decor=["🌻", "🎨", "🥖", "🌻"], land="fr"),
    "us": dict(mon="🍔", mon_name="Burger Bot", sky=["#ffd27f", "#fff5dc"], ground="#8d6e63", grass="#9ccc65",
               decor=["🌵", "🚕", "🌭", "🌵"], land="us"),
    "au": dict(mon="🐊", mon_name="Croc King (BOSS)", sky=["#ffb347", "#ffe9c7"], ground="#c1440e", grass="#d4a017",
               decor=["🦘", "🌿", "🐨", "🌿"], land="au", boss=True),
    "eg": dict(mon="🦂", mon_name="Scorpion Pharaoh (BOSS)", sky=["#ffd59e", "#fff4e0"], ground="#d2a65a", grass="#e0c070",
               decor=["🌵", "🐪", "🏺", "🌵"], land="eg", boss=True),
    "ghost": dict(mon="👻", mon_name="Lost Ghost", sky=["#2b2d5b", "#5a4a8a"], ground="#3d3354", grass="#6a5acd",
                  decor=["🕯️", "🕸️", "🍄", "🕯️"], land="ghost"),
    "grand": dict(mon="🐉", mon_name="Sky Dragon (FINAL BOSS)", sky=["#6ec6ff", "#fdfcff"], ground="#e6e6fa", grass="#ffffff",
                  decor=["🌈", "⭐", "☁️", "🌈"], land="grand", boss=True),
}


def zh_html(text, show_py, hide=""):
    body = ruby(text, hide) if show_py else html.escape(text).replace("\n", "<br>")
    body = body.replace("（  ）", "<span class='blank'>？</span>")
    return body.replace("【", "<u class='ul'>").replace("】", "</u>")


def both(text, hide=""):
    return {"py": zh_html(text, True, hide), "zh": zh_html(text, False)}


def speakable(text):
    return text.replace("【", "").replace("】", "").replace("（  ）", "，空格，").replace("\n", "。")


def build():
    countries, questions, passages, by_country = [], {}, {}, {}
    for c in COUNTRIES:
        d = {k: c[k] for k in ("id", "flag", "name", "zh", "area", "area_en", "area_zh", "color", "souvenir",
                               "souvenir_en", "blurb", "tip_en")}
        d["tip_zh"] = both(c["tip_zh"])
        d.update(THEMES[c["id"]])
        countries.append(d)
        by_country[c["id"]] = []

    def add(qid, cid, area, stem, stem_en, opts, opts_en, why_en, why_zh, passage=None):
        hide = stem[stem.index("【") + 1: stem.index("】")] if "【" in stem else ""
        questions[qid] = dict(
            id=qid, c=cid, area=area, stem=both(stem, hide if area == "pinyin" else ""), en=stem_en,
            say=speakable(stem.replace(hide, "……") if area == "pinyin" and hide else stem),
            opts=[dict(t=o, py="" if area == "pinyin" or len(o) > 14 else plain(o), en=(opts_en or [""] * 4)[i])
                  for i, o in enumerate(opts)],
            why_en=why_en, why_zh=both(why_zh), p=passage)
        by_country[cid].append(qid)

    for c in COUNTRIES:
        bank = BANK_BY_AREA.get(c["area"])
        if bank:
            for i, (s, se, o, oe, we, wz) in enumerate(bank):
                add(f"{c['area']}-{i + 1}", c["id"], c["area"], s, se, o, oe, we, wz)
    for p in READING:
        passages[p["id"]] = dict(kind="reading", title=p["title"], title_en=p["title_en"],
                                 paras=[dict(both(zh), en=en) for zh, en in p["text"]],
                                 say=speakable("".join(zh for zh, _ in p["text"])))
        for i, (s, se, o, oe, we, wz) in enumerate(p["qs"]):
            add(f"{p['id']}-{i + 1}", "au", "reading", s, se, o, oe, we, wz, p["id"])
    for p in CLOZE:
        passages[p["id"]] = dict(kind=p["kind"], title=p["title"], title_en=p["title_en"],
                                 paras=[dict(both(p["text"]), en=p["text_en"])], say=speakable(p["text"]))
        for i, (s, se, o, oe, we, wz) in enumerate(p["qs"]):
            add(f"{p['id']}-{i + 1}", "eg", "cloze", s, se, o, oe, we, wz, p["id"])
    return dict(countries=countries, questions=questions, passages=passages, byCountry=by_country,
                ghost=THEMES["ghost"], grand=THEMES["grand"])


def game_html():
    from pathlib import Path
    tpl = (Path(__file__).parent / "game.html").read_text(encoding="utf-8")
    data = json.dumps(build(), ensure_ascii=False).replace("</", "<\\/")
    return tpl.replace("/*__GAME_DATA__*/null", data)
