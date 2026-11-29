import os
from datetime import datetime
from ipaddress import ip_network
from pathlib import Path
from zoneinfo import ZoneInfo


BASE_DIR = Path(__file__).resolve().parents[2]
APP_DIR = BASE_DIR / "app"
DATA_DIR = BASE_DIR / "data"
CONFIG_DIR = DATA_DIR / "config"
ENV_DIR = CONFIG_DIR / "env"

WEB_DIR = APP_DIR / "web"
STATIC_DIR = WEB_DIR / "static"
TEMPLATES_DIR = WEB_DIR / "templates"

TEMP_DIR = DATA_DIR / "temp"
OUTPUT_DIR = DATA_DIR / "output"
JOBS_DIR = DATA_DIR / "jobs"

ENV_FILE = ENV_DIR / "ytconvert" / ".env"

APP_NAME = os.getenv("APP_NAME", "YTConvert")
APP_URL = os.getenv("APP_URL", "http://127.0.0.1:8000")
APP_ENV = os.getenv("APP_ENV", "production")
APP_IS_DEBUG = os.getenv("APP_IS_DEBUG", "false").lower() in {
    "1", "true", "yes", "on"
}

TIMEZONE = os.getenv("TIMEZONE", "Asia/Seoul")
tz_seoul = ZoneInfo(TIMEZONE)

TRUSTED_PROXY_NETS = [
    ip_network("127.0.0.1/32"),
    ip_network("::1/128"),
]

PRIVATE_OR_LOCAL_NETS = [
    ip_network("0.0.0.0/8"),
    ip_network("10.0.0.0/8"),
    ip_network("127.0.0.0/8"),
    ip_network("169.254.0.0/16"),
    ip_network("172.16.0.0/12"),
    ip_network("192.168.0.0/16"),
    ip_network("224.0.0.0/4"),
    ip_network("240.0.0.0/4"),
    ip_network("::/128"),
    ip_network("::1/128"),
    ip_network("fc00::/7"),
    ip_network("fe80::/10"),
    ip_network("ff00::/8"),
]


def get_current_time() -> datetime:
    return datetime.now(tz_seoul)


def get_plugin_state_change_time() -> str:
    return get_current_time().isoformat()


class Settings:
    APP_NAME = APP_NAME
    APP_URL = APP_URL
    APP_ENV = APP_ENV
    APP_IS_DEBUG = APP_IS_DEBUG
    TIMEZONE = TIMEZONE


settings = Settings()

cache_plugin_state: dict[str, object] = {}

TEMPLATES_CONTEXT = {
    "site_name": APP_NAME,
    "app_url": APP_URL,
}
