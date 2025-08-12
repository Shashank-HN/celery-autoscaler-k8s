# Celery Task Queue Autoscaling with Kubernetes and KEDA

This project demonstrates a dynamic, auto-scaling system for Celery workers running on Kubernetes. It uses **KEDA (Kubernetes Event-driven Autoscaling)** to monitor a Redis message queue and automatically scale the number of Celery worker pods based on the queue depth.

This repository is the result of a hands-on assignment to build a robust, real-world task processing system.



---

## Architecture

The system works as follows:
1.  A **Python script (`task_generator.py`)** sends tasks to a **Redis** message broker.
2.  **Celery Worker Pods**, running in a Kubernetes `Deployment`, consume tasks from the Redis queue.
3.  **KEDA** continuously monitors the length of the task queue in Redis.
4.  When the queue length exceeds a configured threshold, KEDA automatically scales up the number of Celery worker pods.
5.  When the queue is empty, KEDA scales the workers back down to the minimum count, saving resources.

---

## Features

* **Dynamic Autoscaling:** Workers scale from 1 up to 10 pods based on real-time demand.
* **Multiple Task Types:** Includes simulated CPU-intensive and I/O-bound tasks.
* **Containerized:** The entire Celery application is containerized with Docker.
* **Declarative Deployment:** All Kubernetes resources are defined in YAML manifests.
* **Local Development:** Fully deployable on a local machine using Minikube.

---

## Getting Started

### Prerequisites

* [Minikube](https://minikube.sigs.k8s.io/docs/start/)
* [Docker](https://www.docker.com/products/docker-desktop/) (or another Minikube-compatible driver like VirtualBox)
* [kubectl](https://kubernetes.io/docs/tasks/tools/install-kubectl-windows/)
* Python 3.8+

### Installation & Usage

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/celery-autoscaler-k8s.git](https://github.com/your-username/celery-autoscaler-k8s.git)
    cd celery-autoscaler-k8s
    ```

2.  **Start Minikube:** (Using the VirtualBox driver is recommended if Docker causes network issues)
    ```bash
    minikube start --driver=virtualbox --memory=4096 --cpus=2
    ```

3.  **Set Docker Environment:** Point your local Docker client to Minikube's internal Docker daemon.
    ```powershell
    # PowerShell on Windows
    minikube -p minikube docker-env | Invoke-Expression
    ```

4.  **Build the Celery Worker Image:**
    ```
    docker build -t celery-worker:latest .
    ```

5.  **Deploy KEDA and Application Resources:**
    ```
    # Install KEDA
    kubectl apply --server-side -f [https://github.com/kedacore/keda/releases/download/v2.14.0/keda-2.14.0.yaml](https://github.com/kedacore/keda/releases/download/v2.14.0/keda-2.14.0.yaml)

    # Deploy Redis, Celery Workers, and the KEDA Scaler
    kubectl apply -f Deployment/
    ```

6.  **Run the Task Generator:**
    * Open a **new terminal** and forward the Redis port:
        ```
        kubectl port-forward service/redis-service 6379:6379
        ```
    * In your original terminal, install Python dependencies and run the script:
        ```
        pip install -r requirements.txt
        python task_generator.py
        ```

7.  Observe the pods scaling in a separate terminal.
    ```
    kubectl get pods -w
    ```

---

##  Troubleshooting

For common setup and scaling issues, please see our detailed guides:
* **[Basic Troubleshooting Guide](./docs/BASIC_TROUBLESHOOTING.md)** (For setup issues like `ImagePullBackOff` and driver problems).
* **[Scaling Troubleshooting Guide](./docs/SCALING_TROUBLESHOOTING.md)** (If your pods are running but not scaling).