# Use Python slim base
FROM python:3.11-slim

WORKDIR /app

# Install build-essential safely
RUN apt-get update || true && \
    apt-get install -y --no-install-recommends build-essential ca-certificates apt-transport-https && \
    rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the app code
COPY . .

# Create a non-root user
RUN useradd -ms /bin/bash appuser
# Switch to non-root user
USER appuser

# Environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    FLASK_ENV=production

# Argument for which app to run (good/bad)
ARG APP_FOLDER=bad
ENV APP_FOLDER=${APP_FOLDER}

# Expose ports
EXPOSE 5000 

# Run the selected app
CMD ["sh", "-c", "python3 ${APP_FOLDER}/vulpy.py"]

