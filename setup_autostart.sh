#!/bin/bash

# Скрипт для настройки автозапуска бота

PROJECT_DIR="/home/misha/project"

echo "=== Настройка автозапуска Telegram бота ==="
echo ""

# Проверяем, запущен ли бот
if pgrep -f "python3.*bot.py" > /dev/null; then
    echo "⚠️  Бот уже запущен. Остановите его перед настройкой автозапуска."
    echo "Для остановки: pkill -f 'python3.*bot.py'"
    exit 1
fi

echo "Выберите способ автозапуска:"
echo "1) Systemd service (рекомендуется)"
echo "2) Cron job"
echo "3) Показать инструкции для ручной настройки"
echo ""

read -p "Введите номер (1-3): " choice

case $choice in
    1)
        echo ""
        echo "=== Настройка через Systemd ==="
        echo ""
        echo "Для установки systemd service выполните следующие команды:"
        echo ""
        echo "1. Скопируйте service файл:"
        echo "   sudo cp $PROJECT_DIR/telegram-bot.service /etc/systemd/system/"
        echo ""
        echo "2. Включите автозапуск:"
        echo "   sudo systemctl daemon-reload"
        echo "   sudo systemctl enable telegram-bot"
        echo ""
        echo "3. Запустите бота:"
        echo "   sudo systemctl start telegram-bot"
        echo ""
        echo "4. Проверьте статус:"
        echo "   sudo systemctl status telegram-bot"
        echo ""
        echo "Или используйте скрипт управления:"
        echo "   $PROJECT_DIR/manage_bot.sh install"
        echo "   $PROJECT_DIR/manage_bot.sh start"
        ;;
        
    2)
        echo ""
        echo "=== Настройка через Cron ==="
        echo ""
        echo "Добавьте в crontab следующую строку:"
        echo ""
        echo "   @reboot $PROJECT_DIR/start_bot.sh"
        echo ""
        echo "Для редактирования crontab выполните:"
        echo "   crontab -e"
        echo ""
        echo "Или добавьте автоматически:"
        echo "   (crontab -l 2>/dev/null; echo '@reboot $PROJECT_DIR/start_bot.sh') | crontab -"
        echo ""
        read -p "Добавить в crontab автоматически? (y/n): " auto_add
        if [[ $auto_add =~ ^[Yy]$ ]]; then
            (crontab -l 2>/dev/null; echo "@reboot $PROJECT_DIR/start_bot.sh") | crontab -
            echo "✅ Cron job добавлен"
        fi
        ;;
        
    3)
        echo ""
        echo "=== Ручная настройка ==="
        echo ""
        echo "1. Systemd service:"
        echo "   - Файл: $PROJECT_DIR/telegram-bot.service"
        echo "   - Скопируйте в /etc/systemd/system/"
        echo "   - Выполните: systemctl enable telegram-bot"
        echo ""
        echo "2. Cron job:"
        echo "   - Файл: $PROJECT_DIR/start_bot.sh"
        echo "   - Добавьте в crontab: @reboot $PROJECT_DIR/start_bot.sh"
        echo ""
        echo "3. Скрипт управления:"
        echo "   - Файл: $PROJECT_DIR/manage_bot.sh"
        echo "   - Используйте для управления systemd service"
        ;;
        
    *)
        echo "Неверный выбор"
        exit 1
        ;;
esac

echo ""
echo "=== Дополнительная информация ==="
echo ""
echo "Логи бота:"
echo "  - Systemd: sudo journalctl -u telegram-bot -f"
echo "  - Cron: tail -f $PROJECT_DIR/bot.log"
echo ""
echo "Управление:"
echo "  - Systemd: $PROJECT_DIR/manage_bot.sh {start|stop|restart|status}"
echo "  - Cron: pkill -f 'python3.*bot.py' (для остановки)"
echo ""
echo "Проверка автозапуска:"
echo "  - Перезагрузите сервер и проверьте, что бот запустился автоматически"

