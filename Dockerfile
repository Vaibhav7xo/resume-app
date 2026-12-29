FROM python:3.12-slim
WORKDIR /app
RUN pip install flask psycopg2-binary gunicorn
COPY app.py .
CMD ["gunicorn", "-b", "0.0.0.0:8000", "app:app"]
