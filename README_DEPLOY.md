# Развертывание Telegram бота на Ubuntu сервере

## Подготовка

### 1. Подготовка сервера
```bash
# На сервере выполните:
sudo ./deploy.sh
```

### 2. Загрузка файлов
```bash
# С локальной машины:
chmod +x upload.sh
./upload.sh root@YOUR_SERVER_IP
```

### 3. Настройка конфигурации
```bash
# На сервере отредактируйте config.json:
sudo nano /opt/telegram-bot/config.json
```

## Управление ботом

### Команды управления
```bash
# Запуск
/opt/telegram-bot/manage.sh start

# Остановка
/opt/telegram-bot/manage.sh stop

# Перезапуск
/opt/telegram-bot/manage.sh restart

# Статус
/opt/telegram-bot/manage.sh status

# Просмотр логов
/opt/telegram-bot/manage.sh logs

# Обновление кода
/opt/telegram-bot/manage.sh update
```

### Systemd команды
```bash
# Запуск
sudo systemctl start telegram-bot

# Остановка
sudo systemctl stop telegram-bot

# Перезапуск
sudo systemctl restart telegram-bot

# Статус
sudo systemctl status telegram-bot

# Автозапуск
sudo systemctl enable telegram-bot

# Отключить автозапуск
sudo systemctl disable telegram-bot
```

## Мониторинг

### Просмотр логов
```bash
# Логи systemd
sudo journalctl -u telegram-bot -f

# Логи приложения
tail -f /var/log/telegram-bot/bot.log
```

### Мониторинг ресурсов
```bash
# Использование памяти
ps aux | grep python

# Использование диска
df -h

# Сетевые соединения
netstat -tulpn | grep python
```

## Бэкапы

### Автоматические бэкапы
Бэкапы создаются автоматически каждый день в 2:00 AM в `/opt/backups/telegram-bot/`

### Ручной бэкап
```bash
/opt/telegram-bot/backup.sh
```

### Восстановление из бэкапа
```bash
# Остановить бота
sudo systemctl stop telegram-bot

# Восстановить базу данных
cp /opt/backups/telegram-bot/history_YYYYMMDD_HHMMSS.db /opt/telegram-bot/history.db

# Восстановить конфигурацию
cp /opt/backups/telegram-bot/config_YYYYMMDD_HHMMSS.json /opt/telegram-bot/config.json

# Запустить бота
sudo systemctl start telegram-bot
```

## Обновление

### Обновление кода
```bash
# Через manage.sh
/opt/telegram-bot/manage.sh update

# Или вручную
cd /opt/telegram-bot
sudo -u telegram-bot git pull
sudo systemctl restart telegram-bot
```

### Обновление зависимостей
```bash
cd /opt/telegram-bot
sudo -u telegram-bot source venv/bin/activate
sudo -u telegram-bot pip install -r requirements.txt --upgrade
sudo systemctl restart telegram-bot
```

## Безопасность

### Firewall
```bash
# Разрешить SSH
sudo ufw allow ssh

# Разрешить HTTP/HTTPS (если нужен веб-интерфейс)
sudo ufw allow 80
sudo ufw allow 443

# Включить firewall
sudo ufw enable
```

### SSL сертификаты (если нужен HTTPS)
```bash
# Установить certbot
sudo apt install certbot

# Получить сертификат
sudo certbot --nginx -d yourdomain.com
```

## Устранение неполадок

### Бот не запускается
```bash
# Проверить статус
sudo systemctl status telegram-bot

# Проверить логи
sudo journalctl -u telegram-bot -n 50

# Проверить конфигурацию
python3 -m py_compile /opt/telegram-bot/bot.py
```

### Проблемы с правами доступа
```bash
# Исправить права
sudo chown -R telegram-bot:telegram-bot /opt/telegram-bot
sudo chmod +x /opt/telegram-bot/bot.py
```

### Проблемы с базой данных
```bash
# Проверить базу данных
sqlite3 /opt/telegram-bot/history.db ".tables"

# Создать резервную копию
cp /opt/telegram-bot/history.db /opt/telegram-bot/history.db.backup
```

## Структура проекта на сервере

```
/opt/telegram-bot/
├── bot.py                 # Основной файл бота
├── config.json           # Конфигурация
├── requirements.txt      # Зависимости Python
├── manage.sh            # Скрипт управления
├── backup.sh            # Скрипт бэкапа
├── venv/                # Виртуальное окружение
├── handlers/            # Обработчики
├── services/            # Сервисы
├── data/                # Данные
└── logs/                # Логи

/var/log/telegram-bot/   # Логи приложения
/opt/backups/telegram-bot/ # Бэкапы
```

## Контакты

При возникновении проблем:
1. Проверьте логи: `sudo journalctl -u telegram-bot -f`
2. Проверьте статус: `sudo systemctl status telegram-bot`
3. Проверьте конфигурацию: `cat /opt/telegram-bot/config.json`






