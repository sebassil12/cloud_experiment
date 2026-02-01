FROM python:3.12

WORKDIR /app

# Install system dependencies (needed for psycopg if not using binary, but we use binary)
# Just cleaning up apt to be safe
RUN apt-get update && apt-get clean

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "main.py"]
