# Система полуавтоматического бэкапа Telegram бота

## Обзор

Эта система предоставляет полуавтоматические инструменты для создания и восстановления бэкапов вашего Telegram бота на сервере. Поддерживаются различные типы бэкапов и автоматическое управление ими.

## Файлы системы

- `backup_server.sh` - Основной скрипт для создания бэкапов
- `restore_backup.sh` - Скрипт для восстановления бэкапов
- `backup_config.json` - Конфигурационный файл
- `README_BACKUP.md` - Данная инструкция

## Типы бэкапов

### 1. Полный бэкап (`full`)
- Весь код проекта
- Базы данных
- Конфигурационные файлы
- Логи приложения
- Конфигурация systemd
- **Размер**: 50-200MB

### 2. Бэкап данных (`data`)
- База данных `history.db`
- База данных `botdata.db`
- Пользовательские данные
- **Размер**: 10-50MB

### 3. Бэкап конфигурации (`config`)
- `config.json`
- `config.py`
- Конфигурация systemd
- **Размер**: 1-5MB

### 4. Бэкап логов (`logs`)
- Логи приложения
- Логи systemd
- **Размер**: 5-20MB

## Использование

### Создание бэкапа

```bash
# Сделать скрипт исполняемым
chmod +x backup_server.sh

# Полный бэкап
./backup_server.sh root@192.168.1.100 full

# Бэкап только данных
./backup_server.sh root@192.168.1.100 data

# Бэкап только конфигурации
./backup_server.sh root@192.168.1.100 config

# Бэкап только логов
./backup_server.sh root@192.168.1.100 logs
```

### Восстановление бэкапа

```bash
# Сделать скрипт исполняемым
chmod +x restore_backup.sh

# Восстановить полный бэкап
./restore_backup.sh root@192.168.1.100 ./backups/telegram-bot-backup-full-20241201_120000.tar.gz

# Восстановить бэкап данных
./restore_backup.sh root@192.168.1.100 ./backups/telegram-bot-backup-data-20241201_120000.tar.gz
```

## Структура бэкапов

### На сервере
```
/opt/backups/telegram-bot/
├── full_backup_YYYYMMDD_HHMMSS.tar.gz
├── logs_backup_YYYYMMDD_HHMMSS.tar.gz
├── systemd_backup_YYYYMMDD_HHMMSS.tar.gz
├── history_YYYYMMDD_HHMMSS.db
├── botdata_YYYYMMDD_HHMMSS.db
├── config_YYYYMMDD_HHMMSS.json
└── safety_backups/
    ├── history_YYYYMMDD_HHMMSS.db
    ├── botdata_YYYYMMDD_HHMMSS.db
    └── config_YYYYMMDD_HHMMSS.json
```

### Локально
```
./backups/
├── telegram-bot-backup-full-YYYYMMDD_HHMMSS.tar.gz
├── telegram-bot-backup-data-YYYYMMDD_HHMMSS.tar.gz
├── telegram-bot-backup-config-YYYYMMDD_HHMMSS.tar.gz
└── telegram-bot-backup-logs-YYYYMMDD_HHMMSS.tar.gz
```

## Процесс создания бэкапа

1. **Проверка подключения** - Проверяется доступность сервера
2. **Подтверждение** - Пользователь подтверждает создание бэкапа
3. **Остановка бота** - Бот временно останавливается для безопасности
4. **Создание бэкапа** - Создается бэкап на сервере
5. **Запуск бота** - Бот запускается обратно
6. **Скачивание** - Бэкап скачивается на локальную машину
7. **Архивирование** - Создается итоговый архив
8. **Очистка** - Удаляются старые бэкапы (старше 30 дней)

## Процесс восстановления

1. **Проверка подключения** - Проверяется доступность сервера
2. **Проверка файла** - Проверяется существование файла бэкапа
3. **Подтверждение** - Пользователь подтверждает восстановление
4. **Резервная копия** - Создается резервная копия текущего состояния
5. **Остановка бота** - Бот временно останавливается
6. **Восстановление** - Восстанавливаются данные из бэкапа
7. **Запуск бота** - Бот запускается обратно
8. **Проверка** - Проверяется статус работы бота

## Безопасность

### Автоматические резервные копии
- Перед восстановлением автоматически создается резервная копия
- Резервные копии сохраняются в `/opt/backups/telegram-bot/safety_backups/`

### Очистка старых бэкапов
- Автоматически удаляются бэкапы старше 30 дней
- Настраивается в `backup_config.json`

### SSH ключи
- Рекомендуется использовать SSH ключи вместо паролей
- Настройте SSH ключи для безопасного подключения

## Мониторинг

### Проверка статуса бота
```bash
ssh root@192.168.1.100 'sudo systemctl status telegram-bot'
```

### Просмотр логов
```bash
ssh root@192.168.1.100 'sudo journalctl -u telegram-bot -f'
```

### Проверка бэкапов на сервере
```bash
ssh root@192.168.1.100 'ls -la /opt/backups/telegram-bot/'
```

## Автоматизация

### Cron для автоматических бэкапов
```bash
# Добавить в crontab для ежедневного бэкапа в 2:00 AM
0 2 * * * /path/to/backup_server.sh root@192.168.1.100 full
```

### Скрипт для регулярных бэкапов
```bash
#!/bin/bash
# daily_backup.sh

# Полный бэкап каждый день
./backup_server.sh root@192.168.1.100 full

# Бэкап данных каждый час
./backup_server.sh root@192.168.1.100 data
```

## Устранение неполадок

### Проблемы с подключением
```bash
# Проверить SSH подключение
ssh -v root@192.168.1.100

# Проверить SSH ключи
ssh-add -l
```

### Проблемы с правами доступа
```bash
# Исправить права на сервере
ssh root@192.168.1.100 'sudo chown -R telegram-bot:telegram-bot /opt/telegram-bot'
```

### Проблемы с бэкапом
```bash
# Проверить место на диске
ssh root@192.168.1.100 'df -h'

# Проверить логи бэкапа
ssh root@192.168.1.100 'sudo journalctl -u telegram-bot -n 50'
```

### Восстановление из резервной копии
```bash
# Остановить бота
ssh root@192.168.1.100 'sudo systemctl stop telegram-bot'

# Восстановить из резервной копии
ssh root@192.168.1.100 'sudo -u telegram-bot cp /opt/backups/telegram-bot/safety_backups/history_YYYYMMDD_HHMMSS.db /opt/telegram-bot/history.db'

# Запустить бота
ssh root@192.168.1.100 'sudo systemctl start telegram-bot'
```

## Конфигурация

### Настройка backup_config.json
```json
{
  "backup_settings": {
    "local_backup_dir": "./backups",
    "remote_project_dir": "/opt/telegram-bot",
    "remote_backup_dir": "/opt/backups/telegram-bot",
    "retention_days": 30,
    "compression": true,
    "include_logs": true,
    "include_systemd": true
  }
}
```

### Настройка серверов
```json
{
  "servers": {
    "production": {
      "host": "root@your-server-ip",
      "description": "Продакшн сервер",
      "backup_schedule": "daily",
      "retention_days": 30
    }
  }
}
```

## Рекомендации

### Регулярность бэкапов
- **Полный бэкап**: Еженедельно
- **Бэкап данных**: Ежедневно
- **Бэкап конфигурации**: При изменениях
- **Бэкап логов**: Еженедельно

### Хранение бэкапов
- Локально: для быстрого доступа
- На сервере: для автоматического восстановления
- В облаке: для долгосрочного хранения

### Тестирование восстановления
- Регулярно тестируйте восстановление на тестовом сервере
- Проверяйте целостность данных после восстановления
- Документируйте процесс восстановления

## Поддержка

При возникновении проблем:
1. Проверьте логи: `sudo journalctl -u telegram-bot -f`
2. Проверьте статус: `sudo systemctl status telegram-bot`
3. Проверьте конфигурацию: `cat /opt/telegram-bot/config.json`
4. Проверьте бэкапы: `ls -la /opt/backups/telegram-bot/`

## Лицензия

Этот проект распространяется под лицензией MIT.


