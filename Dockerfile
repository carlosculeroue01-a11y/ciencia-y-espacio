FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir aliens-eye
COPY aliens_core.py bot.py ./
CMD ["python", "bot.py"]
