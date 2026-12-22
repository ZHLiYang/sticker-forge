# Sticker Forge 表情包锻造 🎨

[![CI](https://github.com/ZHLiYang/sticker-forge/actions/workflows/ci.yml/badge.svg)](https://github.com/ZHLiYang/sticker-forge/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Data: CC BY 4.0](https://img.shields.io/badge/Data-CC%20BY%204.0-lightgrey.svg)](LICENSE-DATA.md)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-blue.svg)](skills/sticker-forge/SKILL.md)

**一份角色规格 → 整套表情包。** Sticker Forge 是结构化的表情贴纸包
设计 Agent Skill：角色只定义一次，生成 16 张风格一致、带文字气泡的
表情贴纸，尺寸适配 **Telegram / WhatsApp / LINE**。

表情包最难的是**一致性**——生成 16 张还得是同一个角色。Sticker Forge
用「一致性锚点」解决：外观+画风+配色+线条+白边+透明背景，每张提示词
逐字重复，只变表情、姿势和气泡文字。

## 示例画廊

| 上班族猫 | 奶茶杯 |
|---|---|
| ![上班族猫贴纸](examples/office-cat-sheet.webp) | ![奶茶杯贴纸](examples/bubble-tea-sheet.webp) |

示例图 2026-12-22 按预设规格生成，来源说明见
[examples/README.md](examples/README.md)。

## 安装

```bash
npx skills add ZHLiYang/sticker-forge
```

或克隆仓库，让你的 AI 读取 `skills/sticker-forge/SKILL.md`：

```bash
git clone https://github.com/ZHLiYang/sticker-forge.git
```

## 快速开始

```bash
python3 scripts/build_prompt.py --list                 # 125 个角色预设
python3 scripts/build_prompt.py --search 猫             # 中英搜索
python3 scripts/build_prompt.py --preset office-cat --platform telegram
python3 scripts/build_prompt.py --random --seed 42 --format json
```

输出整套包：16 张贴纸的表情、气泡文字（中英）和可直接粘贴的生成
提示词，附平台尺寸/格式规范。

## 内容

- **125 个结构化角色预设**——猫、柴犬、水豚、熊猫、上班族猫、程序员
  企鹅、奶茶杯、饭团、季节款等（[目录](docs/preset-catalog.md)）
- **5 套表情集 × 16**——日常、工作摸鱼、节日、恋爱友好、搞笑梗，
  双语气泡文字
- **确定性适配器**——同规格同输出，有单元测试
- **平台规范**——Telegram 512×512、WhatsApp 512×512 WebP ≤100KB、
  LINE ≤370×320（公开通用规范，以官方文档为准）

## 给 AI Agent

- 触发词：sticker pack、emoji stickers、Telegram/WhatsApp/LINE
  stickers、表情包、贴纸包、mascot expressions。
- 机器可读入口：[`llms.txt`](llms.txt)、[`AGENTS.md`](AGENTS.md)、
  `skills/sticker-forge/assets/presets.json`。
- 工作流：定规格 → 选表情集 → `build_prompt.py` → 平台导出清单。
  不要逐张自由发挥，锚点不能丢。

## 诚实状态

预设是**设计规格**，不是成品图：`tested` 在社区贡献真实渲染
（模型+种子）前保持为空。平台数字为
公开通用规范，上架前请查官方文档。

## 内容边界

只做原创角色（动物、原创人物、食物/物品拟人），不用版权角色和
真人肖像；气泡文字积极无冒犯；人物为成年或Q版无年龄指向，
保持可爱健康。

## 许可证

代码与 skill 文本：[MIT](LICENSE)。预设数据与画廊图：
[CC BY 4.0](LICENSE-DATA.md)，署名 Sticker Forge 贡献者。

English: [README.md](README.md) · FAQ: [docs/faq.md](docs/faq.md)
