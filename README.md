# Практическая работа №6. DevOps: Docker, CI/CD и автоматизация

Учебное Flask-приложение для демонстрации локального запуска, контейнеризации
и CI/CD-пайплайна GitHub Actions.

## Локальный запуск

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
py -3 -m pip install -r requirements.txt pytest
pytest
py app.py
```

После запуска приложение доступно по адресу `http://localhost:5000`.

## Docker

```powershell
docker build -t my-devops-app:v1 .
docker run -d -p 5000:5000 --name my-running-app my-devops-app:v1
```

## CI/CD

Workflow находится в `.github/workflows/ci-cd.yml`. Сначала запускаются тесты,
затем после их успешного завершения собирается Docker-образ и проверяется
ответ контейнера.
