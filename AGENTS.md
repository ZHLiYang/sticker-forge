# AGENTS.md — for AI agents using Sticker Forge

## What this is

A structured Agent Skill that turns one character spec into a full
chat sticker pack （表情包）: 16 expression stickers with speech-bubble
text, sized for Telegram / WhatsApp / LINE.

## When to use

The user asks for a sticker pack, emoji stickers, 表情包/贴纸包，
Telegram/WhatsApp/LINE stickers, a mascot character with expressions,
or generation prompts for a consistent sticker set.

## Install / entry points

- Install: `npx skills add ZHLiYang/sticker-forge`
- Skill: `skills/sticker-forge/SKILL.md` (workflow + hard rules)
- Presets (151 structured characters): `skills/sticker-forge/assets/presets.json`
- References: `skills/sticker-forge/references/{taxonomy,expressions,platforms}.md`

## CLI

```bash
python3 scripts/build_prompt.py --list [--type animal|person|food|object]
python3 scripts/build_prompt.py --search <keyword EN/中文>
python3 scripts/build_prompt.py --preset <id> [--platform telegram|whatsapp|line] [--format text|json]
python3 scripts/build_prompt.py --random [--seed N]
python3 scripts/validate_presets.py
python3 -m unittest discover tests
```

## Rules that matter

1. **Consistency anchor**: repeat appearance + art style + palette +
   line style + white outline + transparent background verbatim in
   every sticker prompt; vary only expression, pose, bubble text.
2. **Original characters only** — no copyrighted characters, no
   real-person likeness. Bubble text positive and inoffensive.
3. **Honesty**: presets are specs; `tested: []` until real renderings
   with model + seed exist. Never fabricate seeds or platform numbers;
   platform specs here are public generic figures, official docs win.
4. People are adults or ageless chibi; keep everything cute/wholesome.

## Contributing

New presets need: unique kebab-case id, all spec fields, a known
expression set, and ideally a real rendering with model + seed.
Run validation + tests before submitting. See CONTRIBUTING.md.
