"""Hanyu Pinyin helper with fixes for polyphonic characters pypinyin often misreads."""
import re
from functools import lru_cache

from pypinyin import Style, load_phrases_dict, pinyin

HAN = re.compile(r"[一-鿿]")

# phrases pypinyin gets wrong (or may get wrong) in our texts
load_phrases_dict({
    "称职": [["chèn"], ["zhí"]], "参差": [["cēn"], ["cī"]], "参差不齐": [["cēn"], ["cī"], ["bù"], ["qí"]],
    "勉强": [["miǎn"], ["qiǎng"]], "处理": [["chǔ"], ["lǐ"]], "着急": [["zháo"], ["jí"]],
    "得了": [["dé"], ["le"]], "觉得": [["jué"], ["de"]], "记得": [["jì"], ["de"]], "懂得": [["dǒng"], ["de"]],
    "顾不上": [["gù"], ["bú"], ["shàng"]], "一下子": [["yí"], ["xià"], ["zi"]], "长大": [["zhǎng"], ["dà"]],
    "好好": [["hǎo"], ["hǎo"]], "还是": [["hái"], ["shì"]], "还帮": [["hái"], ["bāng"]], "还停": [["hái"], ["tíng"]],
    "还记得": [["hái"], ["jì"], ["de"]], "都": [["dōu"]], "教练": [["jiào"], ["liàn"]], "教导": [["jiào"], ["dǎo"]],
    "为什么": [["wèi"], ["shén"], ["me"]], "因为": [["yīn"], ["wèi"]], "以为": [["yǐ"], ["wéi"]],
    "睡觉": [["shuì"], ["jiào"]], "差": [["chà"]], "地上": [["dì"], ["shang"]], "草地": [["cǎo"], ["dì"]],
    "一只": [["yì"], ["zhī"]], "只好": [["zhǐ"], ["hǎo"]], "只要": [["zhǐ"], ["yào"]], "只有": [["zhǐ"], ["yǒu"]],
    "只能": [["zhǐ"], ["néng"]], "只是": [["zhǐ"], ["shì"]], "只等": [["zhǐ"], ["děng"]],
    "便宜": [["pián"], ["yi"]], "得到": [["dé"], ["dào"]], "得奖": [["dé"], ["jiǎng"]],
    "穿不下": [["chuān"], ["bu"], ["xià"]], "答不出来": [["dá"], ["bu"], ["chū"], ["lái"]],
    "学不好": [["xué"], ["bu"], ["hǎo"]], "想了想": [["xiǎng"], ["le"], ["xiǎng"]],
    "了解": [["liǎo"], ["jiě"]], "了不起": [["liǎo"], ["bu"], ["qǐ"]], "朝": [["cháo"]],
    "名列前茅": [["míng"], ["liè"], ["qián"], ["máo"]], "倾盆大雨": [["qīng"], ["pén"], ["dà"], ["yǔ"]],
    "屋檐": [["wū"], ["yán"]], "排行榜": [["pái"], ["háng"], ["bǎng"]], "一曝十寒": [["yí"], ["pù"], ["shí"], ["hán"]],
    "呛": [["qiàng"]], "呛了": [["qiàng"], ["le"]], "种族": [["zhǒng"], ["zú"]], "各种": [["gè"], ["zhǒng"]],
    "数量": [["shù"], ["liàng"]], "质量": [["zhì"], ["liàng"]], "力量": [["lì"], ["liàng"]], "商量": [["shāng"], ["liang"]],
    "大约": [["dà"], ["yuē"]], "发呆": [["fā"], ["dāi"]], "一模一样": [["yì"], ["mú"], ["yí"], ["yàng"]],
    "七上八下": [["qī"], ["shàng"], ["bā"], ["xià"]], "转眼间": [["zhuǎn"], ["yǎn"], ["jiān"]],
    "领奖台": [["lǐng"], ["jiǎng"], ["tái"]], "行": [["xíng"]], "不行": [["bù"], ["xíng"]],
    "银行": [["yín"], ["háng"]], "重要": [["zhòng"], ["yào"]], "尊重": [["zūn"], ["zhòng"]],
    "严重": [["yán"], ["zhòng"]], "沉重": [["chén"], ["zhòng"]], "再次": [["zài"], ["cì"]], "爷爷": [["yé"], ["ye"]], "奶奶": [["nǎi"], ["nai"]], "妈妈": [["mā"], ["ma"]], "爸爸": [["bà"], ["ba"]], "弟弟": [["dì"], ["di"]], "妹妹": [["mèi"], ["mei"]], "哥哥": [["gē"], ["ge"]], "姐姐": [["jiě"], ["jie"]], "叔叔": [["shū"], ["shu"]], "都会": [["dōu"], ["huì"]],
})

# 地 is a particle (de) unless part of a real noun
DI_NOUNS = ("地方", "地上", "草地", "地球", "土地", "地点", "地区", "地铁", "大地", "场地", "当地", "本地", "陆地", "地面", "原地", "欢天喜地")
# 得 as dé
DE_VERBS = ("得到", "获得", "得了", "得意", "取得", "得奖", "得分", "得最多", "得到最多", "得第")


@lru_cache(maxsize=4096)
def py_list(text: str):
    """Return a list of (char, pinyin or '') pairs."""
    syl = pinyin(text, style=Style.TONE, heteronym=False, errors=lambda s: [[""] for _ in s])
    out = []
    for i, ch in enumerate(text):
        p = syl[i][0] if i < len(syl) else ""
        if not HAN.match(ch):
            p = ""
        elif ch == "地" and not any(n in text[max(0, i - 3): i + 3] for n in DI_NOUNS):
            p = "de"
        elif ch == "得":
            win = text[max(0, i - 1): i + 4]
            p = "dé" if any(v in win for v in DE_VERBS) else ("de" if text[max(0, i - 1): i + 1] not in ("觉得", "记得", "懂得") else "de")
        elif ch == "着" and text[i:i + 2] != "着急":
            p = "zhe"
        elif ch == "了" and text[i:i + 2] not in ("了解", "了不"):
            p = "le"
        out.append((ch, p))
    # tone sandhi for 一 (yī → yí before 4th tone, yì before others)
    for i, (ch, p) in enumerate(out):
        if ch != "一" or i + 1 >= len(out):
            continue
        prev = out[i - 1][0] if i else ""
        nxt_ch, nxt = out[i + 1]
        if prev == "第" or not nxt or nxt_ch == "一":
            out[i] = ("一", "yī"); continue
        fourth = any(c in nxt for c in "àèìòùǜ")
        out[i] = ("一", "yí" if fourth else "yì")
    return out


def plain(text: str) -> str:
    return " ".join(p for _, p in py_list(text) if p)


def ruby(text: str, hide: str = "") -> str:
    """HTML with pinyin above each character. Characters inside `hide` get no pinyin."""
    html, i = [], 0
    hide_spans = []
    if hide:
        j = text.find(hide)
        if j >= 0:
            hide_spans = range(j, j + len(hide))
    for k, (ch, p) in enumerate(py_list(text)):
        if p and k not in hide_spans:
            html.append(f"<ruby>{ch}<rt>{p}</rt></ruby>")
        else:
            html.append(ch.replace("\n", "<br>"))
    return "".join(html)
