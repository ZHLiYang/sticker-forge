# Sticker Forge 🎨

[![CI](https://github.com/ZHLiYang/sticker-forge/actions/workflows/ci.yml/badge.svg)](https://github.com/ZHLiYang/sticker-forge/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Data: CC BY 4.0](https://img.shields.io/badge/Data-CC%20BY%204.0-lightgrey.svg)](LICENSE-DATA.md)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-blue.svg)](skills/sticker-forge/SKILL.md)

**One character spec → a full chat sticker pack.** Sticker Forge is a
structured Agent Skill for designing 表情包 (chat sticker packs): define
a character once, and generate a consistent set of 16 expression
stickers with speech-bubble text, sized for **Telegram, WhatsApp and
LINE**.

The hard part of sticker packs is consistency — 16 generations that
still look like the same character. Sticker Forge solves it with a
**consistency anchor**: appearance + art style + palette + line style +
white outline + transparent background, repeated verbatim in every
prompt. Only the expression, pose and bubble text change.

## Gallery

| Office Cat 上班族猫 | Bubble Tea 奶茶杯 |
|---|---|
| ![Office Cat sticker sheet](examples/office-cat-sheet.webp) | ![Bubble Tea sticker sheet](examples/bubble-tea-sheet.webp) |

Example sheets generated 2026-12-22 from preset specs; see
[examples/README.md](examples/README.md) for provenance.

## Install

```bash
npx skills add ZHLiYang/sticker-forge
```

Or clone and point your agent at `skills/sticker-forge/SKILL.md`:

```bash
git clone https://github.com/ZHLiYang/sticker-forge.git
```

## Quick start

```bash
python3 scripts/build_prompt.py --list                 # 103 character presets
python3 scripts/build_prompt.py --search 猫             # search EN/中文
python3 scripts/build_prompt.py --preset office-cat --platform telegram
python3 scripts/build_prompt.py --random --seed 42 --format json
```

Each run prints the full pack: 16 stickers with expression, bubble text
（中文/English) and a ready-to-paste generation prompt per sticker, plus
the platform canvas/format spec.

## What's inside

- **103 structured character presets** — cats, shiba, capybara, panda,
  office cat, dev penguin, milk-tea cup, onigiri, seasonal characters…
  ([catalog](docs/preset-catalog.md))
- **5 expression sets × 16** — daily 日常， work 工作摸鱼， festive 节日，
  sweet 恋爱友好， meme 搞笑梗， each with bilingual bubble text
- **Deterministic adapter** — same spec in, same pack out; unit-tested
- **Platform specs** — Telegram 512×512, WhatsApp 512×512 WebP ≤100 KB,
  LINE ≤370×320 (public generic specs; official docs win)

## For AI agents

- Trigger phrases: sticker pack, emoji stickers, Telegram/WhatsApp/LINE
  stickers, 表情包， mascot expressions, chat stickers.
- Machine-readable entry points: [`llms.txt`](llms.txt),
  [`AGENTS.md`](AGENTS.md), `skills/sticker-forge/assets/presets.json`.
- Workflow: spec → expression set → `build_prompt.py` → platform export
  checklist. Never free-form stickers one by one; keep the anchor.

## Honest status

Presets are **design specs**, not finished art: `tested` is empty until
community renderings with model + seed are contributed. The example
Platform figures are
public generic specs; always check official documentation before
submitting a pack.

## Content boundary

Original characters only (animals, original people, food/object
characters). No copyrighted characters, no real-person likeness.
Bubble text is positive and inoffensive. People are adults or ageless
chibi; everything stays cute and wholesome.

## License

Code and skill text: [MIT](LICENSE). Preset data and gallery
images: [CC BY 4.0](LICENSE-DATA.md) — attribution to Sticker Forge
contributors.

中文说明：[README.zh-CN.md](README.zh-CN.md) · FAQ: [docs/faq.md](docs/faq.md)
