from celery import Celery

# Defining the Celery application 
# broker URL points to the Kubernetes service for Redis
celery = Celery(
    'tasks',
    broker='redis://redis-service:6379/0',
    backend='redis://redis-service:6379/0',
    include=['app.tasks']
)

if __name__ == '__main__':
    celery.start()