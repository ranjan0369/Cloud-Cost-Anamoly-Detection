# Use official lightweight Python image
FROM python:3.11-slim

# Set working directory to /app
WORKDIR /app

# Install system dependencies for pandas
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements.txt first for build cache
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire project into the container
COPY . .

# Ensure /app is in PYTHONPATH
ENV PYTHONPATH=/app

# Optional: run unit tests during build
RUN pytest -q || true

# Default command: run analyzer with sample data
CMD ["python", "main.py", "--file", "data/aws_billing_sample.csv"]