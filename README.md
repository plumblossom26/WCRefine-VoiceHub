# WCRefine VoiceHub

WCRefine 的独立音色目录与语音网关。首版目录收录 FV、Fish、原神和日漫音色，客户端统一按 `contentType` 显示为明星、真人、二次元。二次元组保留明确标记为“原神”或“日漫”的条目，不混入星铁、崩坏、鸣潮、蔚蓝档案等其他来源。

## 接口

- `GET /health`
- `GET /v1/audio/voice/catalog?contentType=anime&q=派蒙&offset=0&limit=50`
- `GET /v1/audio/voice/list`：当前 Fish 账号的私有音色
- `POST /v1/audio/speech`：OpenAI 兼容文本转语音入口
- `POST /v1/audio/voice-clone`
- `DELETE /v1/audio/voice/{id}`

公共目录无需网关令牌，其余接口使用：

```http
Authorization: Bearer PROXY_TOKEN
```

## 本地运行

```bash
cp .env.example .env
set -a; source .env; set +a
npm test
npm start
```

## Docker

```bash
docker build -t wcrefine-voice-hub .
docker run --rm -p 8787:8787 --env-file .env wcrefine-voice-hub
```

## 目录格式

```json
{
  "id": "fish:VOICE_ID",
  "name": "音色名称",
  "provider": "fish",
  "providerVoiceId": "VOICE_ID",
  "contentType": "human",
  "avatar": "https://...",
  "description": "",
  "sourceCategory": "Fish音色"
}
```

密钥只通过服务器环境变量注入。FV、原神、日漫首版提供目录数据；对应合成适配器在接口稳定后接入，Fish 合成链路可直接使用。

完整部署步骤见 [`docs/DEPLOY.md`](docs/DEPLOY.md)。
