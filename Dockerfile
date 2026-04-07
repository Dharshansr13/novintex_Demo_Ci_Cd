FROM python:3.9-slim

WORKDIR /app

# Install flask directly
RUN pip install flask

# Copy all files
COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
