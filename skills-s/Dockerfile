FROM python:alpine
MAINTAINER LIKITH
WORKDIR /app
copy . .
RUN pip install --no-cache-dir -r requirements.txt
EXPOSE 5000
CMD ["python","app.py"]
