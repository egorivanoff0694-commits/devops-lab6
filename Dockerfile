# Базовый образ с установленным Python
FROM python:3.10-slim

# Создаем рабочую директорию внутри контейнера
WORKDIR /app

# Копируем файл зависимостей и устанавливаем их
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем исходный код приложения
COPY . .

# Открываем порт 5000 для доступа извне
EXPOSE 5000

# Команда для запуска приложения
CMD ["python", "app.py"]
