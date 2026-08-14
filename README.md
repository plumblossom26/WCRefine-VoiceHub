# WCRefine VoiceHub

WCRefine 的公共音色目录仓库。应用通过 `contentType` 展示明星、真人和二次元分类；供应商字段只用于网关路由。

当前目录：

- FV：1548 条
- Fish：635 条
- 原神：64 条
- 日漫：1037 条
- 合计：3284 条

目录文件：[`catalog/voices.json`](catalog/voices.json)

```json
{
  "id": "fish:VOICE_ID",
  "name": "音色名称",
  "provider": "fish",
  "providerVoiceId": "VOICE_ID",
  "contentType": "human",
  "avatar": "https://...",
  "description": "",
  "sourceCategory": "Fish音色",
  "enabled": false,
  "sortOrder": 0
}
```

反代、缓存和 TTS 路由已迁移至 [WCRefine-VoiceGateway](https://github.com/plumblossom26/WCRefine-VoiceGateway)。

数据来源与处理规则见 [`SOURCES.md`](SOURCES.md)。
