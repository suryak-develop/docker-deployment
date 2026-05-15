# ── Base Image ──────────────────────────────────────────────
FROM python:3.11-slim

# ── Metadata ────────────────────────────────────────────────
LABEL maintainer="Surya K <suryak.develop@gmail.com>"
LABEL description="Dockerized Flask Application"

# ── Set working directory ────────────────────────────────────
WORKDIR /app

# ── Install dependencies first (layer caching) ───────────────
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ── Copy application code ────────────────────────────────────
COPY . .

# ── Environment variables ────────────────────────────────────
ENV APP_ENV=production
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# ── Expose port ──────────────────────────────────────────────
EXPOSE 5000

# ── Run the application ──────────────────────────────────────
CMD ["gunicorn", "--workers", "2", "--bind", "0.0.0.0:5000", "app:app"]
