FROM python:3.9-alpine

WORKDIR /app

COPY app.py .

# Правильные окончания строк для Linux
RUN apk add --no-cache dos2unix && \
    dos2unix app.py && \
    apk del dos2unix

EXPOSE 8000

CMD ["python", "-u", "app.py"]