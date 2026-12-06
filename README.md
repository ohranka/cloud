# FastAPI Backend-Frontend в Kubernetes

Учебное backend-frontend приложение без JavaScript. Оба сервиса написаны на Python и FastAPI.

## Архитектура

```text
Интернет
   |
   | http://PUBLIC_IP:30080
   v
frontend Service (NodePort)
   |
   v
frontend Deployment (2 replicas)
   |
   | http://backend:8080
   v
backend Service (ClusterIP)
   |
   v
backend Deployment (2 replicas)
```

Frontend отдаёт HTML-страницу и проксирует запросы `/api` во внутренний backend. Backend не имеет внешнего адреса.

## Структура

```text
backend/                       Backend FastAPI-приложение
frontend/                      Frontend FastAPI-приложение
k8s/backend-deployment.yaml    Backend Deployment
k8s/backend-service.yaml       Backend Service
k8s/frontend-deployment.yaml   Frontend Deployment
k8s/frontend-service.yaml      Frontend Service
```

## Требования

- Docker Desktop для сборки образов;
- Docker Hub или другой доступный container registry;
- Kubernetes/k3s;
- `kubectl`.

## 1. Сборка и публикация образов

Замените `DOCKERHUB_USERNAME` на имя пользователя Docker Hub:

```powershell
docker login
docker build -t DOCKERHUB_USERNAME/cloud-task-backend:1.0 ./backend
docker build -t DOCKERHUB_USERNAME/cloud-task-frontend:1.0 ./frontend
docker push DOCKERHUB_USERNAME/cloud-task-backend:1.0
docker push DOCKERHUB_USERNAME/cloud-task-frontend:1.0
```

После этого замените `DOCKERHUB_USERNAME` в двух Deployment YAML-файлах на своё имя.

## 2. Установка k3s на VM Yandex Cloud

На Ubuntu VM выполните:

```bash
curl -sfL https://get.k3s.io | sh -
sudo k3s kubectl get nodes
```

Для удобства:

```bash
echo "alias kubectl='sudo k3s kubectl'" >> ~/.bashrc
source ~/.bashrc
```

Кластер должен показать узел со статусом `Ready`.

## 3. Развёртывание

В каталоге проекта выполните:

```bash
kubectl apply -f k8s/backend-deployment.yaml
kubectl apply -f k8s/backend-service.yaml
kubectl apply -f k8s/frontend-deployment.yaml
kubectl apply -f k8s/frontend-service.yaml
```

Проверка:

```bash
kubectl get deployments
kubectl get pods -o wide
kubectl get services
```

## 4. Доступ извне

Разрешите TCP-порт `30080` в Security Group Yandex Cloud и, если включён UFW, выполните:

```bash
sudo ufw allow 30080/tcp
```

Frontend будет доступен по адресу:

```text
http://PUBLIC_VM_IP:30080
```

Backend через frontend:

```text
http://PUBLIC_VM_IP:30080/api
```

## 5. Проверка репликации backend

```bash
kubectl get pods -l app=backend
kubectl describe service backend
```

Должны работать две backend-реплики, а Service должен иметь два endpoint-а.

Для проверки автоматического восстановления:

```bash
kubectl delete pod -l app=backend
kubectl get pods -l app=backend -w
```

Deployment создаст новые Pod автоматически.

## 6. Удаление приложения

```bash
kubectl delete -f k8s/frontend-service.yaml
kubectl delete -f k8s/frontend-deployment.yaml
kubectl delete -f k8s/backend-service.yaml
kubectl delete -f k8s/backend-deployment.yaml
```

## Соответствие заданию

- Backend: FastAPI, внутренний порт `8080`, две реплики.
- Frontend: FastAPI, внешний порт `30080`, проксирование в backend.
- Backend Service: `ClusterIP`, доступен только внутри кластера.
- Frontend Service: `NodePort`, доступен по публичному IP VM.
- YAML-файлы Deployment и Service находятся в каталоге `k8s`.
