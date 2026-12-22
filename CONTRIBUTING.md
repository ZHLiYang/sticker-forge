# Contributing / 贡献指南

Welcome! Sticker Forge grows by tested, original character presets.

## Add a preset / 新增预设

1. Add an entry to `skills/sticker-forge/assets/presets.json` with all
   spec fields (see `references/taxonomy.md`), unique kebab-case `id`.
2. Original characters only — no copyrighted characters, no real-person
   likeness, bubble text positive and inoffensive.
3. Ideally include a real rendering in `tested` with `model` + `seed`.
   Never fabricate test evidence; empty `tested: []` is honest.
4. Update `docs/preset-catalog.md` and README preset counts.
5. Run `python3 scripts/validate_presets.py` and
   `python3 -m unittest discover tests` — both must pass.

## Other contributions

Expression-set improvements, platform-spec corrections (cite official
docs), translations, and gallery renderings are all welcome. By
contributing preset data/images you agree to CC BY 4.0; code/skill
text contributions are MIT.

欢迎贡献原创角色预设：字段齐全、id 唯一、最好附真实渲染（模型+种子），
不编造实测；提交前跑校验与测试。
