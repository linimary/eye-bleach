FROM python:3.12-alpine

EXPOSE 8080

WORKDIR /eye-bleach

COPY app.py .

CMD ["python", "app.py"]