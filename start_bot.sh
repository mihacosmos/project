#!/bin/bash

# Простой скрипт автозапуска бота через cron

PROJECT_DIR="/home/misha/project"
BOT_SCRIPT="$PROJECT_DIR/bot.py"
LOG_FILE="$PROJECT_DIR/bot.log"
PID_FILE="$PROJECT_DIR/bot.pid"

# Функция для проверки, запущен ли бот
is_bot_running() {
    if [ -f "$PID_FILE" ]; then
        local pid=$(cat "$PID_FILE")
        if ps -p "$pid" > /dev/null 2>&1; then
            return 0  # Бот запущен
        else
            rm -f "$PID_FILE"  # Удаляем устаревший PID файл
        fi
    fi
    return 1  # Бот не запущен
}

# Функция запуска бота
start_bot() {
    echo "$(date): Запуск бота..." >> "$LOG_FILE"
    cd "$PROJECT_DIR"
    nohup python3 "$BOT_SCRIPT" >> "$LOG_FILE" 2>&1 &
    local pid=$!
    echo "$pid" > "$PID_FILE"
    echo "$(date): Бот запущен с PID $pid" >> "$LOG_FILE"
}

# Основная логика
if ! is_bot_running; then
    start_bot
else
    echo "$(date): Бот уже запущен" >> "$LOG_FILE"
fi

