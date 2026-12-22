# Expression Sets / 表情分类体系

Five ready-made sets of 16. Each entry: expression + pose + bubble text
（中文 / English). The adapter (`scripts/build_prompt.py`) holds the
canonical list; this file explains when to use which set.
五套现成 16 张表情集；规范列表以适配器代码为准，本文件说明选型。

## daily16 — 日常问候与情绪 / Everyday

The default pack for friends and family chats.
朋友家人群的默认包：你好呀、谢谢你、好的、喜欢你、哈哈哈、呜呜呜、
哼、好困、哇、嘿嘿、我超棒、累了、干饭啦、拜拜、拜托啦、晚安。

## work16 — 工作摸鱼 / Office & slacking

For colleague chats; half sincere, half slacking humour.
同事群专用，一半认真一半摸鱼：早安打工人、工作中、开会中、要截止了、
搞定、有bug、续命咖啡、摸鱼中、加班中、发工资啦、周末啦、周一了、
有想法了、收到、稍等一下、下班啦。

## festive16 — 节日庆典 / Festivals & celebrations

Seasonal packs; swap in the nearest holiday when marketing a set.
季节包，推广时换最近的节日：新年快乐、生日快乐、圣诞快乐、
不给糖就捣蛋、情人节快乐、中秋快乐、春天来啦、夏天快乐、恭喜恭喜、
好运连连、恭喜发财、身体健康、考试加油、出发啦、嗨起来、送你礼物。

## sweet16 — 恋爱友好 / Sweet & affectionate

Couples and close friends; keep it wholesome.
情侣与密友，保持健康可爱：想你了、抱抱、么么哒、人家超可爱、吃醋了、
等你哦、一起嘛、你最棒了、不哭不哭、做个好梦、早安呀、脸红了、
满心是你、贴贴、对不起嘛、一直陪你。

## meme16 — 搞笑梗 / Meme & mood

Internet-mood humour without offensiveness.
网络情绪梗，不冒犯：无语了、随便吧、震惊、尴尬而不失礼貌、躺平了、
卷起来、想暴富、减肥中、刷手机中、要迟到了、没钱了、吃撑了、
冻成狗、热化了、一脸懵、心如止水。

## Bubble-text rules / 气泡文字规范

- Short: ≤6 Chinese characters or ≤3 English words. 短。
- Positive and inoffensive; no profanity, no politics, no real brands.
  积极无冒犯，无脏话、无政治、无真实品牌。
- One bubble per sticker; bold rounded lettering; check rendered text
  character by character — text is the top generation failure.
  一图一气泡；生成后逐字检查文字，这是最常见的翻车点。
- Language follows the preset: `zh` / `en` / `bilingual` (zh first).
  语言按预设：中文 / 英文 / 双语（中文在前）。
