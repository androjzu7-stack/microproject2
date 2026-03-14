# Aplicación de Clasificación de Imágenes en AKS

**Autor:** Andres Rojas  
**Curso:** Micro Proyecto 2  
**Plataforma:** Azure Kubernetes Service (AKS)

## Descripción

Esta aplicación corresponde al punto 2 del Micro Proyecto 2. Consiste en un servicio web desplegado en Azure Kubernetes Service (AKS) capaz de recibir una imagen por HTTP POST, procesarla y devolver una predicción en formato JSON con la clase estimada y su probabilidad.

La aplicación fue contenerizada con Docker, publicada en Docker Hub y desplegada en AKS mediante un `Deployment` y un `Service` de tipo `LoadBalancer`.

## Objetivo

Desplegar en AKS una aplicación de clasificación de imágenes y comprobar su funcionamiento mediante pruebas HTTP.

## Estructura del proyecto

```text
classifier/
├── app.py
├── requirements.txt
├── Dockerfile
├── deployment.yaml
├── service.yaml
├── horse.jpg
├── README.md
└── api/
    └── qr-api/
        ├── app.py
        ├── requirements.txt
        ├── Dockerfile
        ├── deployment.yaml
        ├── service.yaml
        └── README.md
```

## Tecnologías utilizadas

- Azure Kubernetes Service (AKS)
- Azure Portal
- Azure CLI
- kubectl
- Docker
- Docker Hub
- Python
- Flask
- Gunicorn
- MXNet
- GluonCV
- NumPy
- Pillow
- Azure Monitor
- Managed Prometheus

## Verificación del clúster

Antes de desplegar la aplicación, el clúster AKS fue validado de dos formas: desde Cloud Shell y desde la CLI local.

### Verificación desde Cloud Shell

```bash
az aks get-credentials --resource-group aks-micro2-group --name aks-micro2-uni
kubectl get nodes -o wide
kubectl cluster-info
kubectl get ns
```

### Verificación desde CLI local

```bash
az login
az account set --subscription "Azure for Students"
az aks get-credentials --resource-group aks-micro2-group --name aks-micro2-uni --overwrite-existing
kubectl get nodes -o wide
kubectl get pods -A
```

## Construcción y publicación de la imagen

La imagen se construyó para arquitectura `linux/amd64` y se publicó en Docker Hub.

```bash
docker buildx build --platform linux/amd64 -t arz7/img-classifier:v3 --push .
```

## Despliegue en AKS

```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl get pods
kubectl get svc img-classifier-svc
```

## Endpoints disponibles

### Endpoint de salud

```text
/health
```

Este endpoint permite validar que la aplicación se encuentra activa.

### Endpoint de predicción

```text
/predict
```

Este endpoint recibe una imagen usando `multipart/form-data` en el campo `img` y devuelve la clase predicha junto con su probabilidad en formato JSON.

## Pruebas de funcionamiento

### Verificar salud

```bash
curl http://<EXTERNAL-IP>/health
```

Respuesta esperada:

```text
ok
```

### Probar clasificación

```bash
curl -X POST -F img=@horse.jpg http://<EXTERNAL-IP>/predict
```

Ejemplo de respuesta esperada:

```json
{"class":"horse","probability":0.878}
```

## Archivos principales

### `app.py`
Contiene la lógica principal de la aplicación:
- carga del modelo de clasificación
- transformación de la imagen
- predicción
- respuesta en formato JSON

### `requirements.txt`
Incluye las dependencias necesarias para la aplicación.

### `Dockerfile`
Define la imagen de contenedor usada para ejecutar la aplicación en AKS.

### `deployment.yaml`
Define el `Deployment` de Kubernetes para la aplicación.

### `service.yaml`
Expone la aplicación mediante un `Service` de tipo `LoadBalancer`.

## Monitoreo

La aplicación fue observada desde Azure Monitor, utilizando las vistas habilitadas para el clúster:

- **Nodes**
- **Controllers**
- **Containers**

Esto permitió validar:
- estado del clúster
- estado de los nodos
- ejecución del controlador del despliegue
- estado de los pods y contenedores

## Comandos útiles

### Ver pods

```bash
kubectl get pods -o wide
```

### Ver servicios

```bash
kubectl get svc
```

### Ver logs del clasificador

```bash
kubectl logs -l app=img-classifier --tail=50
```

### Reiniciar el deployment

```bash
kubectl rollout restart deployment img-classifier
```

## Ahorro de créditos en Azure

Para evitar consumo innecesario de créditos durante el desarrollo, se utilizó el apagado temporal del clúster cuando no estaba en uso.

### Detener el clúster

```bash
az aks stop --name aks-micro2-uni --resource-group aks-micro2-group
```

### Iniciar nuevamente el clúster

```bash
az aks start --name aks-micro2-uni --resource-group aks-micro2-group
```

## Resultado

Se logró desplegar exitosamente una aplicación de clasificación de imágenes en AKS, validando su funcionamiento mediante peticiones HTTP y comprobando su operación dentro del clúster de Kubernetes en Azure.
