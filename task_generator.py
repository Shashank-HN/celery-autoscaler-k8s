import time
import random
from celery import Celery

# Connect to Celery using the same broker URL as the workers
# Since we run this from our local machine, we need to port-forward Redis
# In a separate terminal, run: kubectl port-forward service/redis-service 6379:6379
CELERY_APP = Celery(
    'tasks',
    broker='redis://localhost:6379/0',
    backend='redis://localhost:6379/0'
)

def send_burst_of_tasks(count=50):
    """Sends a large number of tasks at once."""
    print(f"--- Sending a burst of {count} tasks ---")
    for i in range(count):
        task_type = random.choice(['cpu', 'io'])
        if task_type == 'cpu':
            CELERY_APP.send_task('tasks.cpu_intensive_task', args=[100000])
        else:
            CELERY_APP.send_task('tasks.io_bound_task', args=[2])
    print("--- Burst finished ---")

def send_gradual_tasks(count=60, delay=1):
    """Sends tasks one by one with a delay."""
    print(f"--- Sending {count} tasks gradually (1 every {delay}s) ---")
    for i in range(count):
        CELERY_APP.send_task('tasks.io_bound_task', args=[4])
        print(f"Sent task {i+1}/{count}")
        time.sleep(delay)
    print("--- Gradual sending finished ---")

if __name__ == '__main__':
    print("Select a task submission pattern:")
    print("1: Burst of tasks")
    print("2: Gradual increase in tasks")
    
    choice = input("Enter choice (1 or 2): ")
    
    if choice == '1':
        send_burst_of_tasks()
    elif choice == '2':
        send_gradual_tasks()
    else:
        print("Invalid choice.")
        