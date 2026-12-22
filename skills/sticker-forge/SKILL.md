---
name: sticker-forge
description: Design chat sticker packs （表情包） from one structured character spec — a full set of 16-24 expression stickers with speech-bubble text, sized for Telegram stickers, WhatsApp stickers and LINE stickers. Use when the user asks to create a sticker pack, emoji stickers, chat stickers, 表情包， a mascot character with expressions, or prompts for a consistent sticker set.
license: MIT
metadata:
  version: "0.1.0"
---

# Sticker Forge

Turn one character idea into (1) a structured character spec and (2) a
full sticker-pack prompt list. Always work through the spec first: the
spec's **consistency anchor** (appearance + art style + palette + line
style + outline + background) is repeated verbatim in every sticker
prompt, which is what makes 16 separate generations read as one
character. Never free-form each sticker independently.

## Workflow

1. **Define the character spec** (`references/taxonomy.md`): character
   type, species/role, appearance, art style, palette, line style,
   outline, background, personality. Fill sensible defaults and state them.
2. **Check the library first.** If `assets/presets.json` has a close
   preset (131 structured characters), start from it and say what changed.
3. **Pick an expression set** (`references/expressions.md`): `daily16`,
   `work16`, `festive16`, `sweet16`, or `meme16`. Match the set to the
   audience (office chat → work16, couples → sweet16, holidays → festive16).
4. **Generate the pack list** with the deterministic adapter:
   `python3 scripts/build_prompt.py --preset <id> --platform telegram`
   (also `--list`, `--search 猫`, `--random --seed 42`, `--format json`).
   For a custom character, write the spec in the same shape and apply
   the same anchor rule manually.
5. **Apply platform specs** (`references/platforms.md`): canvas size,
   format, file-size limits, pack-size rules for Telegram / WhatsApp / LINE.
6. **Deliver a pack checklist**: sticker list with expression + bubble
   text, generation prompts, export sizes per platform, file naming
   (`01-hello.png` …), and what still needs human review (text rendering
   is the most common failure — check every bubble).

## Hard rules

- **Original characters only.** No copyrighted characters, no real-person
  likeness, no brand mascots. Animals, original people, food and object
  characters are the library's scope.
- **Consistency anchor is mandatory.** Every prompt repeats the exact
  appearance/style/palette/outline wording; only expression, pose and
  bubble text change. If a generation drifts, regenerate that sticker —
  do not edit the anchor mid-pack.
- **Bubble text:** short (≤6 Chinese characters / ≤3 English words),
  positive and inoffensive, bold rounded lettering, one bubble per
  sticker. Text language follows the spec (`zh` / `en` / `bilingual`).
- **Sticker format:** single character centred, full body, clean
  silhouette, thick white sticker outline, transparent background,
  no watermark, no extra characters, readable at 100×100 px.
- **People** are adults or ageless chibi; keep everything cute and
  wholesome. Nothing sexualised, ever.
- **Honesty:** presets are design specs. `tested` stays `[]` until a
  real rendering with model + seed is contributed — never fabricate
  test evidence, seeds, or platform numbers. Platform figures in the
  references are public generic specs; defer to official docs.

## References

- `references/taxonomy.md` — parameter system + bilingual glossary
- `references/expressions.md` — expression categories and bubble text
- `references/platforms.md` — Telegram / WhatsApp / LINE specs
- `assets/presets.json` — 131 structured character presets
