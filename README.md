# WCRefine VoiceHub

WCRefine 的公共音色目录仓库。应用通过 `contentType` 展示明星、真人和二次元分类；供应商字段只用于网关路由。

当前目录共 3279 条，默认展示 815 条：明星 37、真人 576、精选二次元 202；其余进入未分类并保持隐藏。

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
