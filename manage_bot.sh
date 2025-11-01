#!/bin/bash

# Скрипт для управления автозапуском Telegram бота

SERVICE_NAME="telegram-bot"
SERVICE_FILE="/etc/systemd/system/${SERVICE_NAME}.service"
PROJECT_DIR="/home/misha/project"

case "$1" in
    install)
        echo "Установка автозапуска бота..."
        
        # Копируем service файл
        if [ -f "${PROJECT_DIR}/telegram-bot.service" ]; then
            sudo cp "${PROJECT_DIR}/telegram-bot.service" "$SERVICE_FILE"
            echo "Service файл скопирован"
        else
            echo "Ошибка: файл telegram-bot.service не найден"
            exit 1
        fi
        
        # Перезагружаем systemd
        sudo systemctl daemon-reload
        echo "Systemd перезагружен"
        
        # Включаем автозапуск
        sudo systemctl enable "$SERVICE_NAME"
        echo "Автозапуск включен"
        
        echo "✅ Автозапуск установлен успешно!"
        echo "Для запуска бота выполните: $0 start"
        ;;
        
    start)
        echo "Запуск бота через systemd..."
        sudo systemctl start "$SERVICE_NAME"
        echo "Бот запущен"
        ;;
        
    stop)
        echo "Остановка бота..."
        sudo systemctl stop "$SERVICE_NAME"
        echo "Бот остановлен"
        ;;
        
    restart)
        echo "Перезапуск бота..."
        sudo systemctl restart "$SERVICE_NAME"
        echo "Бот перезапущен"
        ;;
        
    status)
        echo "Статус бота:"
        sudo systemctl status "$SERVICE_NAME"
        ;;
        
    logs)
        echo "Логи бота:"
        sudo journalctl -u "$SERVICE_NAME" -f
        ;;
        
    uninstall)
        echo "Удаление автозапуска..."
        sudo systemctl stop "$SERVICE_NAME" 2>/dev/null
        sudo systemctl disable "$SERVICE_NAME" 2>/dev/null
        sudo rm -f "$SERVICE_FILE"
        sudo systemctl daemon-reload
        echo "✅ Автозапуск удален"
        ;;
        
    *)
        echo "Использование: $0 {install|start|stop|restart|status|logs|uninstall}"
        echo ""
        echo "Команды:"
        echo "  install   - Установить автозапуск"
        echo "  start     - Запустить бота"
        echo "  stop      - Остановить бота"
        echo "  restart   - Перезапустить бота"
        echo "  status    - Показать статус"
        echo "  logs      - Показать логи"
        echo "  uninstall - Удалить автозапуск"
        exit 1
        ;;
esac

