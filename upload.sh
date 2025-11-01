#!/bin/bash

# Скрипт для загрузки файлов на сервер
# Использование: ./upload.sh user@server_ip

set -e

if [ $# -eq 0 ]; then
    echo "Использование: $0 user@server_ip"
    echo "Пример: $0 root@192.168.1.100"
    exit 1
fi

SERVER=$1
PROJECT_DIR="/opt/telegram-bot"

echo "🚀 Загружаем файлы на сервер $SERVER..."

# Файлы для загрузки
FILES=(
    "bot.py"
    "config.json"
    "requirements.txt"
    "handlers/"
    "services/"
    "data/"
    "keyboards.py"
    "logger_service.py"
)

# Создаем временную директорию
TEMP_DIR=$(mktemp -d)
echo "Создаем временную директорию: $TEMP_DIR"

# Копируем файлы во временную директорию
for file in "${FILES[@]}"; do
    if [ -e "$file" ]; then
        echo "Копируем $file..."
        cp -r "$file" "$TEMP_DIR/"
    else
        echo "⚠️  Файл $file не найден, пропускаем"
    fi
done

# Создаем архив
ARCHIVE="telegram-bot-$(date +%Y%m%d_%H%M%S).tar.gz"
cd "$TEMP_DIR"
tar -czf "$ARCHIVE" *
echo "Создан архив: $ARCHIVE"

# Загружаем на сервер
echo "Загружаем на сервер..."
scp "$ARCHIVE" "$SERVER:/tmp/"

# Распаковываем на сервере
echo "Распаковываем на сервере..."
ssh "$SERVER" << EOF
cd $PROJECT_DIR
sudo -u telegram-bot tar -xzf /tmp/$ARCHIVE
sudo chown -R telegram-bot:telegram-bot $PROJECT_DIR
rm /tmp/$ARCHIVE
echo "Файлы успешно загружены и распакованы"
EOF

# Очищаем временную директорию
rm -rf "$TEMP_DIR"

echo "✅ Загрузка завершена!"
echo "Для запуска бота выполните на сервере:"
echo "ssh $SERVER"
echo "sudo systemctl start telegram-bot"
echo "sudo systemctl status telegram-bot"






