# FAQ / 常见问题

## What does Sticker Forge actually output? / 它到底输出什么？

A structured character spec plus a full pack list: 16 stickers, each
with expression, bilingual bubble text and a ready-to-paste generation
prompt, plus platform size/format specs. It does not generate images
itself — pair it with your image model of choice.
输出结构化角色规格+整套清单（16 张：表情、双语气泡文字、可粘贴的
生成提示词、平台尺寸规范）。它本身不生图，配合你常用的图像模型使用。

## Why do my stickers look like different characters? / 为什么不像同一角色？

The consistency anchor was changed or dropped. Repeat appearance +
art style + palette + line style + outline + background verbatim in
every prompt; vary only expression, pose and text. Regenerate drifted
stickers instead of editing the anchor.
锚点被改或丢了。外观+画风+配色+线条+描边+背景逐字重复，只变表情、
姿势、文字；漂移的单张重生成，不要改锚点。

## Which platform size should I export? / 导出什么尺寸？

Telegram 512×512 PNG/WebP; WhatsApp 512×512 WebP ≤100 KB (plus 96×96
tray icon); LINE ≤370×320 PNG (main 240×240, tab 96×74). Public generic
specs — official docs win. Generate large, downscale.
见上；公开通用规范，以官方文档为准。先生成大图再缩小。

## The bubble text came out garbled. / 气泡文字乱码怎么办？

Text rendering is the top failure mode. Keep text short (≤6 Chinese
characters), regenerate that sticker, or generate text-free art and
add bubble text in an editor for a guaranteed-clean result.
文字是最常见翻车点：缩短文字、重生成单张，或生成无字图后用编辑器
加字，保证干净。

## Can I sell sticker packs made with this? / 能商用卖吗？

Yes. Code/skill text is MIT; preset data is CC BY 4.0 (attribution
required). Your own generated art is yours, subject to your image
model's terms and each platform's rules. Original characters only.
可以。代码 MIT、预设数据 CC BY 4.0（需署名）；你生成的图归你，
同时遵守图像模型条款与平台规则。只做原创角色。

## Are the presets tested? / 预设实测过吗？

Not yet — they are design specs, `tested: []`, honestly labelled.
Contribute a rendering with model + seed to fill the first entries.
还没有，是设计规格，`tested` 为空且如实标注。欢迎贡献带模型+种子的
真实渲染。
