FROM python:3.9-slim

WORKDIR /app

COPY todo.py /app/
COPY tests/ /app/tests/

ENV PYTHONUNBUFFERED=1

RUN useradd -m -u 1000 todouser && \
    chown -R todouser:todouser /app

USER todouser

CMD ["python", "todo.py"]
