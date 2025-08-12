# Basic Troubleshooting Guide

This guide covers common errors encountered during the initial setup of the project on Minikube.

---

## Problem: Pods are stuck in `ImagePullBackOff` or `ErrImagePull`

You see this error when running `kubectl get pods`. The events from `kubectl describe pod <pod-name>` show `pull access denied`.

### Cause

This happens for two main reasons with a local Minikube setup:
1.  The `imagePullPolicy` for containers using the `:latest` tag defaults to `Always`, forcing Kubernetes to look on the internet instead of locally.
2.  The Docker image was built in your host machine's Docker daemon, but not inside Minikube's separate Docker daemon.

### Solution

1.  **Set the Image Pull Policy:** Ensure your `Deployment/celery-worker-deployment.yaml` has the `imagePullPolicy` set to `IfNotPresent`.
    ```yaml
    spec:
      containers:
      - name: celery-worker
        image: celery-worker:latest
        imagePullPolicy: IfNotPresent # This line is crucial
    ```
2.  **Build in the Correct Environment:** Before running `docker build`, you **must** connect your terminal to Minikube's Docker environment.
    ```powershell
    # For PowerShell
    minikube -p minikube docker-env | Invoke-Expression
    ```
    Then, run `docker build -t celery-worker:latest .` in the same terminal.

---

## Problem: Minikube fails to start with `--driver=hyperv`

You see the error `PR_HYPERV_MODULE_NOT_INSTALLED`.

### Cause

The Hyper-V virtualization platform is **not available on Windows Home editions**. It is exclusive to Windows Pro, Enterprise, and Education editions.

### Solution

Use a different driver. The **VirtualBox driver** is an excellent and stable alternative.

1.  **Install VirtualBox:**
    ```powershell
    # Using Chocolatey
    choco install virtualbox
    ```
2.  **Start Minikube with the new driver:**
    ```bash
    minikube start --driver=virtualbox --memory=4096 --cpus=2
    ```