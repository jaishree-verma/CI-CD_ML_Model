FROM python:3.12-slim

WORKDIR /app

# Copy requirement specifications
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code and models
COPY application/ ./application/
COPY models/ ./models/

# Expose API port
EXPOSE 8080

# Command to serve application
CMD ["uvicorn", "application.main:app", "--host", "0.0.0.0", "--port", "8080"]
