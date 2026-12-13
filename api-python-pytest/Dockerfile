FROM python:3.14-slim

# Keep Python output unbuffered in container logs and skip .pyc writes
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install dependencies first to leverage Docker layer caching
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy framework source, schemas, and tests
COPY pytest.ini ./
COPY clients ./clients
COPY schemas ./schemas
COPY utils ./utils
COPY tests ./tests

RUN mkdir -p /app/reports

CMD ["pytest"]