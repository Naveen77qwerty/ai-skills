#!/usr/bin/env bash
# Link every enabled skill + the always-on rules into all your coding agents.
# Same as: ./manage install [--dry-run] [--copy] [--no-rules] [--only claude,agents] [--force]
exec python3 "$(dirname "$(readlink -f "$0")")/manage" install "$@"
