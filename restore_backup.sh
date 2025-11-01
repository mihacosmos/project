#!/bin/bash

# Скрипт для восстановления бэкапа на сервере
# Использование: ./restore_backup.sh [user@server_ip] [backup_file]

set -e

# Цвета для вывода
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Функции для вывода
log() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

warn() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

# Проверка параметров
if [ $# -lt 2 ]; then
    echo "Использование: $0 [user@server_ip] [backup_file]"
    echo ""
    echo "Параметры:"
    echo "  user@server_ip  - SSH подключение к серверу (например: root@192.168.1.100)"
    echo "  backup_file     - Путь к файлу бэкапа (например: ./backups/telegram-bot-backup-full-20241201_120000.tar.gz)"
    echo ""
    echo "Примеры:"
    echo "  $0 root@192.168.1.100 ./backups/telegram-bot-backup-full-20241201_120000.tar.gz"
    echo "  $0 root@192.168.1.100 ./backups/telegram-bot-backup-data-20241201_120000.tar.gz"
    echo ""
    echo "Доступные бэкапы:"
    ls -la ./backups/ 2>/dev/null || echo "  Бэкапы не найдены в ./backups/"
    exit 1
fi

SERVER=$1
BACKUP_FILE=$2
REMOTE_PROJECT_DIR="/opt/telegram-bot"
REMOTE_BACKUP_DIR="/opt/backups/telegram-bot"

# Проверяем существование файла бэкапа
if [ ! -f "$BACKUP_FILE" ]; then
    error "Файл бэкапа не найден: $BACKUP_FILE"
    exit 1
fi

log "🔄 Начинаем восстановление бэкапа на сервере $SERVER"
log "Файл бэкапа: $BACKUP_FILE"

# Функция для проверки подключения к серверу
check_connection() {
    log "Проверяем подключение к серверу..."
    if ! ssh -o ConnectTimeout=10 -o BatchMode=yes "$SERVER" "echo 'Подключение успешно'" >/dev/null 2>&1; then
        error "Не удается подключиться к серверу $SERVER"
        exit 1
    fi
    log "✅ Подключение к серверу установлено"
}

# Функция для определения типа бэкапа
detect_backup_type() {
    if [[ "$BACKUP_FILE" == *"full"* ]]; then
        echo "full"
    elif [[ "$BACKUP_FILE" == *"data"* ]]; then
        echo "data"
    elif [[ "$BACKUP_FILE" == *"config"* ]]; then
        echo "config"
    elif [[ "$BACKUP_FILE" == *"logs"* ]]; then
        echo "logs"
    else
        echo "unknown"
    fi
}

# Функция для создания резервной копии перед восстановлением
create_safety_backup() {
    log "Создаем резервную копию перед восстановлением..."
    
    ssh "$SERVER" << EOF
        # Создаем директорию для резервных копий
        sudo mkdir -p $REMOTE_BACKUP_DIR/safety_backups
        sudo chown telegram-bot:telegram-bot $REMOTE_BACKUP_DIR/safety_backups
        
        # Останавливаем бота
        sudo systemctl stop telegram-bot || true
        
        # Создаем резервную копию текущего состояния
        SAFETY_DATE=\$(date +%Y%m%d_%H%M%S)
        
        # Бэкап базы данных
        if [ -f $REMOTE_PROJECT_DIR/history.db ]; then
            sudo -u telegram-bot cp $REMOTE_PROJECT_DIR/history.db $REMOTE_BACKUP_DIR/safety_backups/history_\$SAFETY_DATE.db
        fi
        
        if [ -f $REMOTE_PROJECT_DIR/botdata.db ]; then
            sudo -u telegram-bot cp $REMOTE_PROJECT_DIR/botdata.db $REMOTE_BACKUP_DIR/safety_backups/botdata_\$SAFETY_DATE.db
        fi
        
        # Бэкап конфигурации
        if [ -f $REMOTE_PROJECT_DIR/config.json ]; then
            sudo -u telegram-bot cp $REMOTE_PROJECT_DIR/config.json $REMOTE_BACKUP_DIR/safety_backups/config_\$SAFETY_DATE.json
        fi
        
        if [ -f $REMOTE_PROJECT_DIR/config.py ]; then
            sudo -u telegram-bot cp $REMOTE_PROJECT_DIR/config.py $REMOTE_BACKUP_DIR/safety_backups/config_\$SAFETY_DATE.py
        fi
        
        echo "Резервная копия создана: \$SAFETY_DATE"
EOF
}

# Функция для восстановления полного бэкапа
restore_full_backup() {
    log "Восстанавливаем полный бэкап..."
    
    # Загружаем архив на сервер
    log "Загружаем архив на сервер..."
    scp "$BACKUP_FILE" "$SERVER:/tmp/restore_backup.tar.gz"
    
    ssh "$SERVER" << EOF
        # Распаковываем архив
        cd /tmp
        tar -xzf restore_backup.tar.gz
        
        # Восстанавливаем проект
        if [ -f "full_backup_*.tar.gz" ]; then
            echo "Восстанавливаем проект..."
            sudo -u telegram-bot tar -xzf full_backup_*.tar.gz -C /opt/
        fi
        
        # Восстанавливаем логи
        if [ -f "logs_backup_*.tar.gz" ]; then
            echo "Восстанавливаем логи..."
            sudo tar -xzf logs_backup_*.tar.gz -C /
        fi
        
        # Восстанавливаем systemd конфигурацию
        if [ -f "systemd_backup_*.tar.gz" ]; then
            echo "Восстанавливаем systemd конфигурацию..."
            sudo tar -xzf systemd_backup_*.tar.gz -C /
        fi
        
        # Устанавливаем правильные права
        sudo chown -R telegram-bot:telegram-bot $REMOTE_PROJECT_DIR
        sudo chmod +x $REMOTE_PROJECT_DIR/bot.py
        
        # Перезагружаем systemd
        sudo systemctl daemon-reload
        
        # Очищаем временные файлы
        rm -f /tmp/restore_backup.tar.gz
        rm -f /tmp/*.tar.gz
        rm -f /tmp/*.txt
EOF
}

# Функция для восстановления бэкапа данных
restore_data_backup() {
    log "Восстанавливаем бэкап данных..."
    
    # Загружаем архив на сервер
    log "Загружаем архив на сервер..."
    scp "$BACKUP_FILE" "$SERVER:/tmp/restore_backup.tar.gz"
    
    ssh "$SERVER" << EOF
        # Распаковываем архив
        cd /tmp
        tar -xzf restore_backup.tar.gz
        
        # Восстанавливаем базы данных
        if [ -f "history_*.db" ]; then
            echo "Восстанавливаем базу данных history.db..."
            sudo -u telegram-bot cp history_*.db $REMOTE_PROJECT_DIR/history.db
        fi
        
        if [ -f "botdata_*.db" ]; then
            echo "Восстанавливаем базу данных botdata.db..."
            sudo -u telegram-bot cp botdata_*.db $REMOTE_PROJECT_DIR/botdata.db
        fi
        
        # Восстанавливаем пользовательские данные
        if [ -f "user_data_*.tar.gz" ]; then
            echo "Восстанавливаем пользовательские данные..."
            sudo -u telegram-bot tar -xzf user_data_*.tar.gz -C $REMOTE_PROJECT_DIR/
        fi
        
        # Устанавливаем правильные права
        sudo chown -R telegram-bot:telegram-bot $REMOTE_PROJECT_DIR
        
        # Очищаем временные файлы
        rm -f /tmp/restore_backup.tar.gz
        rm -f /tmp/*.db
        rm -f /tmp/*.tar.gz
EOF
}

# Функция для восстановления бэкапа конфигурации
restore_config_backup() {
    log "Восстанавливаем бэкап конфигурации..."
    
    # Загружаем архив на сервер
    log "Загружаем архив на сервер..."
    scp "$BACKUP_FILE" "$SERVER:/tmp/restore_backup.tar.gz"
    
    ssh "$SERVER" << EOF
        # Распаковываем архив
        cd /tmp
        tar -xzf restore_backup.tar.gz
        
        # Восстанавливаем конфигурационные файлы
        if [ -f "config_*.json" ]; then
            echo "Восстанавливаем config.json..."
            sudo -u telegram-bot cp config_*.json $REMOTE_PROJECT_DIR/config.json
        fi
        
        if [ -f "config_*.py" ]; then
            echo "Восстанавливаем config.py..."
            sudo -u telegram-bot cp config_*.py $REMOTE_PROJECT_DIR/config.py
        fi
        
        # Восстанавливаем systemd конфигурацию
        if [ -f "systemd_config_*.tar.gz" ]; then
            echo "Восстанавливаем systemd конфигурацию..."
            sudo tar -xzf systemd_config_*.tar.gz -C /
        fi
        
        # Устанавливаем правильные права
        sudo chown -R telegram-bot:telegram-bot $REMOTE_PROJECT_DIR
        
        # Перезагружаем systemd
        sudo systemctl daemon-reload
        
        # Очищаем временные файлы
        rm -f /tmp/restore_backup.tar.gz
        rm -f /tmp/*.json
        rm -f /tmp/*.py
        rm -f /tmp/*.tar.gz
EOF
}

# Функция для восстановления бэкапа логов
restore_logs_backup() {
    log "Восстанавливаем бэкап логов..."
    
    # Загружаем архив на сервер
    log "Загружаем архив на сервер..."
    scp "$BACKUP_FILE" "$SERVER:/tmp/restore_backup.tar.gz"
    
    ssh "$SERVER" << EOF
        # Распаковываем архив
        cd /tmp
        tar -xzf restore_backup.tar.gz
        
        # Восстанавливаем логи
        if [ -f "logs_backup_*.tar.gz" ]; then
            echo "Восстанавливаем логи..."
            sudo tar -xzf logs_backup_*.tar.gz -C /
        fi
        
        # Восстанавливаем systemd логи
        if [ -f "systemd_logs_*.txt" ]; then
            echo "Логи systemd сохранены в файл (не восстанавливаются автоматически)"
        fi
        
        # Очищаем временные файлы
        rm -f /tmp/restore_backup.tar.gz
        rm -f /tmp/*.tar.gz
        rm -f /tmp/*.txt
EOF
}

# Функция для запуска бота после восстановления
start_bot() {
    log "Запускаем бота..."
    
    ssh "$SERVER" << EOF
        # Запускаем бота
        sudo systemctl start telegram-bot
        
        # Проверяем статус
        sleep 3
        sudo systemctl status telegram-bot --no-pager
        
        # Показываем последние логи
        echo "Последние логи:"
        sudo journalctl -u telegram-bot -n 10 --no-pager
EOF
}

# Основная логика
main() {
    log "🔧 Восстановление бэкапа Telegram бота"
    echo ""
    
    # Проверяем подключение
    check_connection
    
    # Определяем тип бэкапа
    BACKUP_TYPE=$(detect_backup_type)
    log "Тип бэкапа: $BACKUP_TYPE"
    
    # Показываем информацию о файле
    BACKUP_SIZE=$(du -h "$BACKUP_FILE" | cut -f1)
    log "Размер файла: $BACKUP_SIZE"
    echo ""
    
    # Спрашиваем подтверждение
    warn "⚠️  ВНИМАНИЕ: Восстановление заменит текущие данные на сервере!"
    read -p "Продолжить восстановление? (y/N): " -n 1 -r
    echo ""
    
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        log "Восстановление отменено пользователем"
        exit 0
    fi
    
    # Создаем резервную копию
    create_safety_backup
    
    # Восстанавливаем в зависимости от типа
    case "$BACKUP_TYPE" in
        "full")
            restore_full_backup
            ;;
        "data")
            restore_data_backup
            ;;
        "config")
            restore_config_backup
            ;;
        "logs")
            restore_logs_backup
            ;;
        *)
            error "Неизвестный тип бэкапа: $BACKUP_TYPE"
            exit 1
            ;;
    esac
    
    # Запускаем бота
    start_bot
    
    log "✅ Восстановление завершено успешно!"
    echo ""
    log "📋 Следующие шаги:"
    log "1. Проверьте работу бота: ssh $SERVER 'sudo systemctl status telegram-bot'"
    log "2. Просмотрите логи: ssh $SERVER 'sudo journalctl -u telegram-bot -f'"
    log "3. При необходимости откатитесь к резервной копии в $REMOTE_BACKUP_DIR/safety_backups/"
}

# Запуск основной функции
main "$@"


