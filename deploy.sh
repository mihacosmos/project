#!/bin/bash

# Скрипт для развертывания Telegram бота на Ubuntu сервере
# Использование: ./deploy.sh

set -e  # Остановка при ошибке

echo "🚀 Начинаем развертывание Telegram бота на Ubuntu..."

# Цвета для вывода
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Функция для вывода сообщений
log() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

warn() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Проверяем, что скрипт запущен от root или с sudo
if [[ $EUID -ne 0 ]]; then
   error "Этот скрипт должен быть запущен с правами root или через sudo"
   exit 1
fi

# Обновляем систему
log "Обновляем систему..."
apt update && apt upgrade -y

# Устанавливаем необходимые пакеты
log "Устанавливаем необходимые пакеты..."
apt install -y python3 python3-pip python3-venv git nginx supervisor sqlite3

# Создаем пользователя для бота
log "Создаем пользователя для бота..."
if ! id "telegram-bot" &>/dev/null; then
    useradd -m -s /bin/bash telegram-bot
    log "Пользователь telegram-bot создан"
else
    log "Пользователь telegram-bot уже существует"
fi

# Создаем директорию для проекта
PROJECT_DIR="/opt/telegram-bot"
log "Создаем директорию проекта: $PROJECT_DIR"
mkdir -p $PROJECT_DIR
chown telegram-bot:telegram-bot $PROJECT_DIR

# Переключаемся на пользователя telegram-bot
log "Настраиваем проект под пользователя telegram-bot..."
sudo -u telegram-bot bash << 'EOF'
cd /opt/telegram-bot

# Создаем виртуальное окружение
python3 -m venv venv
source venv/bin/activate

# Устанавливаем зависимости
pip install --upgrade pip
pip install aiogram openpyxl colorama requests

# Создаем структуру проекта
mkdir -p handlers services data logs

# Создаем файл requirements.txt
cat > requirements.txt << 'REQ_EOF'
aiogram==3.4.1
openpyxl==3.1.2
colorama==0.4.6
requests==2.31.0
REQ_EOF

# Создаем systemd service файл
sudo tee /etc/systemd/system/telegram-bot.service > /dev/null << 'SERVICE_EOF'
[Unit]
Description=Telegram Bot Service
After=network.target

[Service]
Type=simple
User=telegram-bot
Group=telegram-bot
WorkingDirectory=/opt/telegram-bot
Environment=PATH=/opt/telegram-bot/venv/bin
ExecStart=/opt/telegram-bot/venv/bin/python bot.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
SERVICE_EOF

# Создаем скрипт для управления ботом
cat > /opt/telegram-bot/manage.sh << 'MANAGE_EOF'
#!/bin/bash

case "$1" in
    start)
        echo "Запускаем бота..."
        sudo systemctl start telegram-bot
        sudo systemctl status telegram-bot
        ;;
    stop)
        echo "Останавливаем бота..."
        sudo systemctl stop telegram-bot
        ;;
    restart)
        echo "Перезапускаем бота..."
        sudo systemctl restart telegram-bot
        sudo systemctl status telegram-bot
        ;;
    status)
        sudo systemctl status telegram-bot
        ;;
    logs)
        sudo journalctl -u telegram-bot -f
        ;;
    update)
        echo "Обновляем код бота..."
        cd /opt/telegram-bot
        sudo -u telegram-bot git pull
        sudo systemctl restart telegram-bot
        ;;
    *)
        echo "Использование: $0 {start|stop|restart|status|logs|update}"
        exit 1
        ;;
esac
MANAGE_EOF

chmod +x /opt/telegram-bot/manage.sh

# Создаем директорию для логов
mkdir -p /var/log/telegram-bot
chown telegram-bot:telegram-bot /var/log/telegram-bot

# Настраиваем logrotate
cat > /etc/logrotate.d/telegram-bot << 'LOGROTATE_EOF'
/var/log/telegram-bot/*.log {
    daily
    missingok
    rotate 30
    compress
    delaycompress
    notifempty
    create 644 telegram-bot telegram-bot
    postrotate
        systemctl reload telegram-bot
    endscript
}
LOGROTATE_EOF

# Создаем скрипт для бэкапа
cat > /opt/telegram-bot/backup.sh << 'BACKUP_EOF'
#!/bin/bash

BACKUP_DIR="/opt/backups/telegram-bot"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR

# Бэкап базы данных
cp /opt/telegram-bot/history.db $BACKUP_DIR/history_$DATE.db

# Бэкап конфигурации
cp /opt/telegram-bot/config.json $BACKUP_DIR/config_$DATE.json

# Бэкап логов
tar -czf $BACKUP_DIR/logs_$DATE.tar.gz /var/log/telegram-bot/

# Удаляем старые бэкапы (старше 30 дней)
find $BACKUP_DIR -name "*.db" -mtime +30 -delete
find $BACKUP_DIR -name "*.json" -mtime +30 -delete
find $BACKUP_DIR -name "*.tar.gz" -mtime +30 -delete

echo "Бэкап создан: $BACKUP_DIR"
BACKUP_EOF

chmod +x /opt/telegram-bot/backup.sh

# Настраиваем cron для автоматического бэкапа
(crontab -u telegram-bot -l 2>/dev/null; echo "0 2 * * * /opt/telegram-bot/backup.sh") | crontab -u telegram-bot -

log "Настройка завершена!"
log "Следующие шаги:"
log "1. Скопируйте файлы проекта в /opt/telegram-bot/"
log "2. Настройте config.json с вашими токенами"
log "3. Запустите бота: /opt/telegram-bot/manage.sh start"
log "4. Проверьте статус: /opt/telegram-bot/manage.sh status"
log "5. Просмотр логов: /opt/telegram-bot/manage.sh logs"






