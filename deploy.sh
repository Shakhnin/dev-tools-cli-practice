#!/bin/bash
set -e
echo "Запуск тестов..."
pytest
echo "Обновление репозитория..."
git pull --ff-only
echo "Запуск приложения..."
python main.py
