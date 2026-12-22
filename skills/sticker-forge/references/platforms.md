# Platform Specs / 平台规范

Public generic specifications for the three target platforms. Platforms
change rules; **always defer to the official documentation** before
submitting. 以下为公开通用规范，上架前以各平台官方文档为准。

## Telegram

- Canvas: 512×512 px — one side exactly 512 px, the other 512 or less.
- Format: PNG or WebP for static stickers; WebM for video stickers;
  animated stickers use the TGS format.
- Background: transparent; keep a small transparent margin so the white
  outline is not clipped.
- Publishing: create and manage packs with the official @Stickers bot;
  each sticker can be assigned emoji for search.

## WhatsApp

- Canvas: 512×512 px exactly.
- Format: WebP; static stickers at most 100 KB each (animated limits
  differ — check official docs).
- Background: transparent.
- Pack rules: at least 3 stickers per pack; a 96×96 px tray icon
  (PNG) represents the pack. Distribution is via sticker-pack apps /
  the WhatsApp sticker API guidelines.

## LINE

- Canvas: each sticker up to 370×320 px; main image 240×240 px;
  tab image 96×74 px.
- Format: PNG with transparency.
- Set sizes: 8 / 16 / 24 / 32 / 40 stickers.
- Publishing: LINE Creators Market with human review — originality and
  text legibility are common rejection reasons; no copyrighted
  characters, no real-person likeness without consent.

## Export checklist / 导出清单

1. Generate at ≥1024 px, downscale to platform canvas (sharper outline).
   先生成大图再缩小，白边更锐利。
2. Verify transparency (no white box) and white outline intact.
   检查透明背景与白边完整。
3. Read every bubble text character by character. 逐字检查气泡文字。
4. Check readability at 100×100 px. 在 100×100 下仍可辨认。
5. Name files in pack order: `01-hello.png`, `02-thanks.png`, …
   按顺序命名文件。
6. Keep the spec + prompts with the pack; they are the reproducibility
   record. 规格与提示词随包保存，作为可复现记录。
