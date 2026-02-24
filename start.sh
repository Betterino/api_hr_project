#!/bin/bash

echo "========================================="
echo "Запуск всех сервисов..."
echo "========================================="

# 1. Запуск RabbitMQ (если еще не запущен)
echo ""
echo "[1/3] Проверка RabbitMQ..."
if ! docker ps | grep -q rabbitmq; then
    echo "Запуск RabbitMQ..."
    docker run -d \
  --name rabbitmq \
  -p 5672:5672 \
  -p 15672:15672 \
  rabbitmq:3-management
    echo "Ожидание запуска RabbitMQ (10 сек)..."
    sleep 60
else
    echo "RabbitMQ уже запущен"
fi

# 2. Запуск основного API (в фоне)
echo ""
echo "[2/3] Запуск API (порт 8000)..."
cd api
uvicorn main:app --reload --port 8000 &
API_PID=$!
python consumer.py & 
CONSUMER_PID=$!
cd ..

# 3. Запуск сервиса интеграции HH (в фоне)
echo ""
echo "[3/3] Запуск Integration HH (порт 8001)..."
cd integration_hh
uvicorn main:app --reload --port 8001 &
HH_PID=$!
cd ..

echo ""
echo "========================================="
echo "✅ Все сервисы запущены!"
echo "========================================="
echo "API:            http://localhost:8000/docs"
echo "Integration HH: http://localhost:8001/docs"
echo "RabbitMQ UI:    http://localhost:15672"
echo ""
echo "Для остановки нажмите Ctrl+C"
echo "========================================="

# Ждем сигнала остановки
trap "echo 'Остановка сервисов...'; kill $API_PID $HH_PID; docker stop rabbitmq; docker rm rabbitmq; exit" SIGINT SIGTERM

# Держим скрипт запущенным
wait