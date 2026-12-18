#!/usr/bin/env bash
# 论文雷达每日任务：北京时区 07:00 运行（crontab: 0 7 * * * /home/yuanwu/papers/scripts/cron/daily.sh）
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$PROJECT_DIR"

mkdir -p logs
exec .venv/bin/python -m src >> logs/daily.log 2>&1
