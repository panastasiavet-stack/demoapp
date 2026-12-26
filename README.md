# DemoApp

Учебное веб-приложение (Flask) с доступом только через VPN (WireGuard)
и авторизацией по стандарту OAuth 2.0 через Google.

Разработчик: [panastasiavet-stack](https://github.com/panastasiavet-stack)

## Страницы приложения

- `/` — главная
- `/about` — о приложении
- `/profile` — профиль пользователя (только после входа)

## Локальный запуск

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python3 app.py
```

## OAuth 2.0

В Google Cloud Console создаётся OAuth 2.0 Client ID (Web application),
redirect URI: `https://10.10.10.1/oauth2/callback`.
Идентификатор и секрет клиента записываются в `.env`.

## Сетевой доступ

nginx на сервере слушает 443 (TLS) и пропускает только адреса
из подсети WireGuard 10.10.10.0/24. Firewall разрешает только SSH
и 51820/udp, поэтому без VPN подключение невозможно.
