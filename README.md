# ⚔️ 小六华文环游大冒险 · P6 Chinese World Adventure

A side-scrolling adventure game for Primary 6 Chinese. **Every monster is a Chinese question.**
The child runs and jumps through 9 countries and defeats monsters by answering correctly.
Defeated monsters drop coins to collect, the character earns EXP and levels up, and each country ends at a portal.
Clearing a country earns a passport stamp.

| Country | Monster | Syllabus area (P6 Paper 2) |
|---|---|---|
| 🇸🇬 Singapore | 🦀 Chilli Crab | 汉语拼音 Hanyu Pinyin (incl. 多音字) |
| 🇨🇳 China | 🥟 Dumpling Slime | 汉字 Correct characters |
| 🇰🇷 Korea | 🍜 Ramyeon Blob | 词语 Choosing the right word |
| 🇯🇵 Japan | 🍙 Onigiri Ninja | 量词与词语搭配 Measure words & collocations |
| 🇬🇧 UK | ☕ Teacup Knight | 关联词 Connectors |
| 🇫🇷 France | 🥐 Croissant Imp | 成语 Idioms |
| 🇺🇸 USA | 🍔 Burger Bot | 句子 Sentences, 病句, 修辞 |
| 🇦🇺 Australia | 🐊 Croc King (boss) | 阅读理解 Reading comprehension |
| 🇪🇬 Egypt | 🦂 Scorpion Pharaoh (boss) | 短文填空 Cloze + 完成对话 Dialogue |
| 🏰 Sky Castle | 🐉 Sky Dragon (final boss) | 15 mixed questions, unlocked with all 9 stamps |
| 🏚️ Ghost Training | 👻 Lost Ghosts | Every question the child got wrong comes back here |

145 original questions in total. Each has English, Hanyu Pinyin, read-aloud, and an explanation in English and Chinese.

## How it plays
- **Controls:** on-screen ◀ ▶ ⤒ ⚔️ buttons (phone/tablet), or ← → to move, ↑/Space to jump, Z to attack, M for the map.
- **Battles:** attack a monster (or bump into it) to open its question. A wrong answer costs 10 HP and shows a tip.
  A second wrong answer shows the full explanation. The child must find the right answer to win the battle.
  If HP reaches 0, the character faints and restarts the map. Monsters already beaten stay beaten.
- **Coins & EXP:** first-try answers drop the most coins (×1.5 in 🟡 Practice, ×2 in 🔴 Exam). EXP raises the level and max HP.
- **Stamps:** beat every monster, walk into the portal 🌀. Get 60% right on the first try to earn a stamp and unlock the next country.
- **Shop:** hats 👑, pets that follow you 🐉🦄🐼, and outfit colours.
- **Help levels** (⚙️ Settings): 🟢 Learn (pinyin + English), 🟡 Practice (pinyin, English on tap), 🔴 Exam (Chinese only; 💡 hint halves the coins).
- **🛂 Passport** has a parent/tutor table of first-try accuracy per syllabus area. A separate column counts only Exam answers with no hint.
- **Saving:** progress saves automatically in the browser. Passport → *Download save file* moves it to another device.
- **Parents:** ⚙️ Settings → *Unlock every country* to revise one topic directly.

## Put it online with Streamlit (free)
1. Create a GitHub repository and upload everything in this folder.
2. Go to https://share.streamlit.io → **Create app** → choose the repository, branch `main`, main file `app.py` → **Deploy**.

## Other ways to run it
- **On your computer:** `pip install -r requirements.txt` then `streamlit run app.py`.
- **No Streamlit at all:** open `dist/index.html` in any browser. It's the whole game in one file.
  It also works on GitHub Pages.

## Files
- `data.py`: all questions (edit here to add more)
- `game.html`: the game (graphics, movement, battles, shop, saving)
- `game_data.py`: adds pinyin to the questions and puts them into the game
- `pinyin_util.py`: pinyin with fixes for 多音字 (地/得/了/一/称…)
- `app.py`: the Streamlit page
- `build_standalone.py`: run `python build_standalone.py` after editing questions to refresh `dist/index.html`

## Adding questions
In `data.py`, each question is one tuple. **The first option is always the right answer** (the game shuffles them):
```python
("他每天都坚（  ）跑步。", "He keeps on running every day.",
 ["持", "特", "待", "侍"], ["(坚持) to persist", "(special)", "(to wait)", "(to serve)"],
 "Why the answer is right, in English.", "用华文解释。"),
```
Use `【 】` for an underlined word and `（  ）` for a blank. If a 多音字 gets the wrong pinyin, add the phrase to
`load_phrases_dict` in `pinyin_util.py`.
