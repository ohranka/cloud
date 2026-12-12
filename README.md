## Архитектура
**Backend** — слушает внутренний порт 8080, отвечает на запросы 

**Frontend** — слушает внешний порт 30080, проксирует запросы api на backend

**Backend Service** — тип ClusterIP,доступен только внутри кластера

**Frontend Service** — тип NodePort,доступен по внешнему ip
## Структура
```text
backend/                       Backend FastAPI-приложение
frontend/                      Frontend FastAPI-приложение
k8s/backend-deployment.yaml    Backend Deployment
k8s/backend-service.yaml       Backend Service
k8s/frontend-deployment.yaml   Frontend Deployment
k8s/frontend-service.yaml      Frontend Service
```
## Сборка образов
```bash
docker build -t augustus729/cloud-task-backend:1.0 ./backend
docker build -t augustus729/cloud-task-frontend:1.0 ./frontend
docker push augustus729/cloud-task-backend:1.0
docker push augustus729/cloud-task-frontend:1.0
```
## Запуск

```bash
kubectl apply -f k8s/backend-deployment.yaml
kubectl apply -f k8s/backend-service.yaml
kubectl apply -f k8s/frontend-deployment.yaml
kubectl apply -f k8s/frontend-service.yaml
```
## Тестирование

Frontend:

```text
http://51.250.82.249:30080
```

Backend через frontend:

```text
http://51.250.82.249:30080/api
```

Проверка репликации backend:

```bash
kubectl get pods -l app=backend
kubectl describe service backend
```

