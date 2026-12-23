# Taxonomy / 参数体系

A sticker character is a structured spec. Fix the spec once; every
sticker in the pack reuses it through the consistency anchor.
一个贴纸角色 = 一份结构化规格。规格定一次，整套贴纸通过「一致性锚点」复用。

## Axes / 参数轴

| Axis | 轴 | Values / 取值示例 |
|---|---|---|
| `character_type` | 角色类型 | `animal` 动物 · `person` 人物 · `food` 食物拟人 · `object` 物品拟人 |
| `species_or_role` | 物种/职业 | cat, shiba inu, office worker cat, programmer penguin… |
| `appearance` | 外观（锚点核心） | one sentence: species + colours + signature item 一句话：物种+配色+标志物 |
| `art_style` | 画风 | soft chibi / flat vector / minimal flat / bold flat / warm watercolour / storybook / 3D clay / needle-felt / pixel art / holographic chrome / risograph print / embroidered patch / crochet amigurumi / gummy jelly / torn-paper collage / hand-drawn doodle / layered paper-cut / vintage badge / 3D puffy vinyl / botanical watercolour / stained glass / linocut print / pop-art halftone / neo-graffiti tattoo flash |
| `palette` | 配色 | 2-4 named colours, fixed for the whole pack 全套固定 2-4 色 |
| `line_style` | 线条 | smooth rounded / bold clean / soft thin / thick bold / soft textured outlines |
| `expression_set` | 表情集 | `daily16` 日常 · `work16` 工作摸鱼 · `festive16` 节日 · `sweet16` 恋爱友好 · `meme16` 搞笑梗 |
| `text_language` | 文字语言 | `zh` 中文 · `en` English · `bilingual` 双语 |
| `bubble_style` | 气泡样式 | rounded / cloud / heart / burst / rectangular speech bubble… |
| `outline` | 描边 | thick white sticker outline（默认白边，聊天背景上最醒目） |
| `background` | 背景 | transparent background（透明，三平台通用） |
| `personality` | 性格 | one line guiding expression choices 一句话，指导表情取舍 |

## Consistency anchor / 一致性锚点

`appearance + art_style + palette + line_style + outline + background`,
repeated verbatim in every sticker prompt. Only expression, pose and
bubble text vary. This is the difference between a *pack* and 16
unrelated pictures.
锚点 = 外观+画风+配色+线条+描边+背景，每张提示词逐字重复；只变表情、姿势、气泡文字。

## Platform size summary / 平台尺寸速览

Public generic specs — always defer to each platform's official docs.
公开通用规范，以各平台官方文档为准。

| Platform | Canvas | Format | Notes |
|---|---|---|---|
| Telegram | 512×512 px (one side exactly 512) | PNG/WebP static, WebM video | via @Stickers bot |
| WhatsApp | 512×512 px exactly | WebP ≤100 KB static | ≥3 per pack, 96×96 tray icon |
| LINE | ≤370×320 px; main 240×240; tab 96×74 | PNG transparent | sets of 8/16/24/32/40, review required |

Details: `platforms.md`.

## Glossary / 双语术语

| EN | 中文 |
|---|---|
| sticker pack | 表情包 / 贴纸包 |
| consistency anchor | 一致性锚点 |
| speech bubble | 文字气泡 |
| expression set | 表情集 |
| white sticker outline | 白色描边（白边） |
| transparent background | 透明背景 |
| chibi | Q版 |
| tray icon | 托盘图标（WhatsApp 包图标） |
| main / tab image | 主图 / 标签图（LINE） |
| seed spec | 种子规格（初始预设，未实测） |

## Seed-spec exception / 种子规格说明

The initial 30 presets are untested design specs (`tested: []`).
New contributions should include a real rendering with model + seed.
初始 30 个预设为未实测设计规格；新贡献应附真实渲染图与模型+种子。
