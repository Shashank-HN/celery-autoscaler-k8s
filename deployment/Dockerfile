# Python runtime as parent image
FROM python:3.9-slim

# working directory
WORKDIR /usr/src/app

# Copy the requirements file into the container
COPY requirements.txt ./

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copying the rest of the application code to container
COPY ./app /usr/src/app/app

# running the Celery worker
# We specify the 'celery' queue to listen to,  for task routing
CMD ["celery", "-A", "app.celery_app", "worker", "-l", "info", "-Q", "celery"]