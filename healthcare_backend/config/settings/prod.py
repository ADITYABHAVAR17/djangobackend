from .base import *  # noqa: F401,F403

env_debug = globals().get("env")
DEBUG = env_debug("DEBUG", default=False) if env_debug else False
