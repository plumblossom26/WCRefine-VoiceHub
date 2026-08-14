# 部署 VoiceHub

GitHub 用于保存代码和音色目录；反代进程需要运行在带公网域名的服务器上。

## 1. 下载并配置

```bash
git clone https://github.com/plumblossom26/WCRefine-VoiceHub.git
cd WCRefine-VoiceHub
cp .env.example .env
openssl rand -hex 32
```

编辑 `.env`：

```dotenv
PORT=8787
PROXY_TOKEN=上一步生成的随机令牌
FISH_API_KEY=Fish服务端密钥
FISH_BASE_URL=https://api.fish.audio
```

## 2. 启动

```bash
docker compose up -d --build
docker compose logs -f voicehub
```

本机检查：

```bash
curl http://127.0.0.1:8787/health
curl 'http://127.0.0.1:8787/v1/audio/voice/catalog?contentType=anime&q=纳西妲&limit=5'
```

## 3. 配置 HTTPS 入口

Nginx 示例：

```nginx
server {
    listen 443 ssl http2;
    server_name voice.example.com;

    ssl_certificate     /etc/letsencrypt/live/voice.example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/voice.example.com/privkey.pem;

    client_max_body_size 50m;
    proxy_read_timeout 300s;

    location / {
        proxy_pass http://127.0.0.1:8787;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto https;
    }
}
```

## 4. 插件配置

```text
供应商：OpenAI兼容
接口地址：https://voice.example.com
API Key：PROXY_TOKEN
合成模型：Fish 当前支持的模型名
```

插件会调用 `POST /v1/audio/speech`。公共目录使用 `GET /v1/audio/voice/catalog`，用户自己的克隆音色使用 `GET /v1/audio/voice/list`。

当前 Fish 的目录、合成、克隆、列表和删除链路已接入；FV、原神、日漫目录已提供，合成适配器后续接入。
