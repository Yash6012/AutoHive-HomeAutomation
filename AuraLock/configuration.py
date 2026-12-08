import json
from pathlib import Path


DEFAULT_CONFIG_PATH = Path(__file__).with_name("config.json")


def load_config(path=DEFAULT_CONFIG_PATH):
    try:
        with Path(path).open(encoding="utf-8") as config_file:
            config = json.load(config_file)
    except FileNotFoundError:
        return {}

    if not isinstance(config, dict):
        raise ValueError("AuraLock configuration must be a JSON object")
    return config


def authorized_users(config):
    users = config.get("authorized_users", [])
    if not isinstance(users, list) or any(not isinstance(user, str) for user in users):
        raise ValueError("authorized_users must be a list of names")
    return {user.strip().casefold() for user in users if user.strip()}