FROM python:3.12-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py .

RUN useradd -u 10001 -m appuser
USER 10001

EXPOSE 5678
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "5678"]