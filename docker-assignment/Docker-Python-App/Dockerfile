# Use a lightweight Python base image
FROM python:3.12-alpine

# Set the working directory
WORKDIR /app

# Copy the application into the container
COPY app.py .

# Expose application port
EXPOSE 8000

# Start the Python application
CMD ["python", "app.py"]