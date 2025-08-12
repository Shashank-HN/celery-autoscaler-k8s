import time
import math
from .celery_app import celery

@celery.task(name='tasks.cpu_intensive_task')
def cpu_intensive_task(iterations: int = 100000):
    """A task that simulates heavy CPU usage."""
    result = 0
    for i in range(iterations):
        result += math.sqrt(i) * math.sin(i)
    return f"CPU-intensive task completed with result {result}"

@celery.task(name='tasks.io_bound_task')
def io_bound_task(delay: float = 2.0):
    """A task that simulates waiting for an I/O operation, like a network call."""
    time.sleep(delay)
    return f"I/O-bound task completed after {delay} seconds."