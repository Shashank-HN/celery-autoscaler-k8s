# Scaling Troubleshooting Guide

Use this guide if your Celery and Redis pods are `Running` correctly, but the worker pods do not scale up when you send a burst of tasks [Only when running the scaling in minicube on the local machine].

---

## Problem: Pods are not scaling up under load

### Symptom

You run `task_generator.py` and send many tasks. You expect to see new `celery-worker` pods being created, but the replica count stays at 1.

### Diagnostic Checklist

The issue lies within the KEDA scaling mechanism. Follow these steps to diagnose it.

#### 1. Check the `ScaledObject`

This is the most important resource. It tells you what KEDA is seeing.

* **Command:** `kubectl describe scaledobject celery-queue-scaler`
* **What to Look For:** The `Events` section at the bottom. The most common error is a DNS or network failure:
    ```
    Type     Reason            Age                  From           Message
    ----     ------            ----                 ----           -------
    Warning  KEDAScalerFailed  5m (x10 over 20m)    keda-operator  connection to redis failed: dial tcp: lookup redis-service on 10.96.0.10:53: server misbehaving
    ```

#### 2. Check the Horizontal Pod Autoscaler (HPA)

KEDA creates an HPA. Let's see its status.

* **Command:** `kubectl get hpa`
* **What to Look For:**
    * **No HPA Found:** If no HPA exists, it means KEDA failed to create one due to the error found in Step 1.
    * **HPA Exists with `<unknown>` Target:** If the `TARGETS` column shows `<unknown>/5`, it means the HPA can't get metrics from KEDA, confirming a communication breakdown.

### Root Cause

The errors above point to a **failure in the in-cluster DNS service**. The KEDA pod is trying to find the Redis pod by its service name (`redis-service`), but the cluster's internal DNS server is not responding correctly. This is a common issue in local Minikube environments, often caused by the host machine's networking (VPNs, firewalls) interfering with the Minikube VM.

### Solutions

1.  **Restart Minikube:** A simple restart can often fix transient network glitches.
    ```bash
    minikube stop
    minikube start
    ```

2.  **Recreate the Cluster with a Different Driver:** If restarting doesn't work, the network configuration may be persistently broken. Using a different driver (like `virtualbox` instead of `docker`, or vice-versa) uses a different network stack and is the most effective fix.
    ```bash
    minikube delete --all
    minikube start --driver=virtualbox # Or --driver=docker
    ```
    After recreating the cluster, you must re-deploy all resources from the beginning.