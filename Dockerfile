FROM python:3.12-slim

# Рабочая директория приложения
WORKDIR /app

# Устанавливаем PDM — менеджер зависимостей проекта
RUN pip install --no-cache-dir pdm

# Сначала копируем только файлы зависимостей — слой кэшируется,
# пока не изменится pyproject.toml или pdm.lock
COPY pyproject.toml pdm.lock README.md ./

# Копируем исходный код приложения
COPY src ./src

# Устанавливаем только production-зависимости и само приложение
RUN pdm install --prod --no-editable

# Делаем python из созданного PDM виртуального окружения доступным
ENV PATH="/app/.venv/bin:$PATH"

EXPOSE 8080

# Точка входа — модуль user_backend
ENTRYPOINT ["python", "-m", "user_backend"]
