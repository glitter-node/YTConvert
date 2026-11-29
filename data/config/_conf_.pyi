from datetime import datetime
from ipaddress import IPv4Network, IPv6Network
from pathlib import Path
from zoneinfo import ZoneInfo

Network = IPv4Network | IPv6Network

BASE_DIR: Path
APP_DIR: Path
DATA_DIR: Path
CONFIG_DIR: Path
ENV_DIR: Path

WEB_DIR: Path
STATIC_DIR: Path
TEMPLATES_DIR: Path

TEMP_DIR: Path
OUTPUT_DIR: Path
JOBS_DIR: Path

ENV_FILE: Path

APP_NAME: str
APP_URL: str
APP_ENV: str
APP_IS_DEBUG: bool

TIMEZONE: str
tz_seoul: ZoneInfo

TRUSTED_PROXY_NETS: list[Network]
PRIVATE_OR_LOCAL_NETS: list[Network]

def get_current_time() -> datetime: ...
def get_plugin_state_change_time() -> str: ...

class Settings:
    APP_NAME: str
    APP_URL: str
    APP_ENV: str
    APP_IS_DEBUG: bool
    TIMEZONE: str

settings: Settings

cache_plugin_state: dict[str, object]

TEMPLATES_CONTEXT: dict[str, str]
