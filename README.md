# hello-mitmproxy

Minimal Docker Compose demo of mitmproxy.

## Usage

```sh
docker compose up -d
```

Mocked by [`addons/mock.py`](addons/mock.py):

```sh
docker compose exec client curl https://api.ip.sb/ip
# 192.0.2.x
```

Everything else passes through:

```sh
docker compose exec client curl -I https://api.github.com
```

Web UI: http://127.0.0.1:8081 (password: `mitmproxy`)

## License

[MIT](LICENSE)
