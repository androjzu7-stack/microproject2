# QR API desplegada en AKS

**Autor:** Andres Rojas  
**Curso:** Micro Proyecto 2  
**Plataforma:** Azure Kubernetes Service (AKS)

## Descripción

Esta aplicación corresponde al punto 3 del Micro Proyecto 2. Consiste en una API REST propia desplegada en Azure Kubernetes Service (AKS), capaz de generar códigos QR dinámicamente a partir de un texto enviado por query string.

La aplicación fue contenerizada con Docker, publicada en Docker Hub y desplegada en AKS mediante un `Deployment` y un `Service` de tipo `LoadBalancer`.

## Objetivo

Desplegar en AKS una aplicación adicional de interés y comprobar su funcionamiento mediante endpoints HTTP.

## Estructura del proyecto

```text
classifier/
└── api/
    └── qr-api/
        ├── app.py
        ├── requirements.txt
        ├── Dockerfile
        ├── deployment.yaml
        ├── service.yaml
        ├── qr.png
        ├── qr2.png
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
- qrcode
- Pillow
- Azure Monitor
- Managed Prometheus

## Verificación del clúster

Antes del despliegue de la API, el clúster AKS fue validado desde Cloud Shell y desde la CLI local.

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
docker buildx build --platform linux/amd64 -t arz7/qr-api:v2 --push .
```

## Despliegue en AKS

```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl get pods -l app=qr-api
kubectl get svc qr-api-svc
```

## Endpoints disponibles

### Endpoint raíz

```text
/
```

Devuelve información básica de la API y ejemplos de uso.

Ejemplo de respuesta:

```json
{"endpoints":{"generate":"/generate?text=Hola_AKS_QR_API_arz7","health":"/health"},"message":"QR API en AKS"}
```

### Endpoint de salud

```text
/health
```

Permite verificar que la API se encuentra activa.

Respuesta esperada:

```text
ok
```

### Endpoint de generación de QR

```text
/generate?text=...
```

Genera una imagen PNG a partir del texto recibido.

Ejemplo de uso:

```text
/generate?text=Hola_AKS_QR_API_arz7
```

## Pruebas de funcionamiento

### Verificar endpoint raíz

```bash
curl http://<EXTERNAL-IP>/
```

Respuesta esperada:

```json
{"endpoints":{"generate":"/generate?text=Hola_AKS_QR_API_arz7","health":"/health"},"message":"QR API en AKS"}
```

### Verificar salud

```bash
curl http://<EXTERNAL-IP>/health
```

Respuesta esperada:

```text
ok
```

### Generar código QR

```bash
curl "http://<EXTERNAL-IP>/generate?text=Hola_AKS_QR_API_arz7" --output qr.png
file qr.png
```

Resultado esperado:

- `/health` responde `ok`
- el archivo `qr.png` se genera correctamente como imagen PNG

Ejemplo de validación:

```text
qr.png: PNG image data, 290 x 290, 1-bit grayscale, non-interlaced
```

## Archivos principales

### `app.py`
Contiene la lógica principal de la API:
- endpoint raíz con mensaje informativo
- endpoint de salud
- endpoint para generación de QR en formato PNG

### `requirements.txt`
Incluye las dependencias necesarias para el funcionamiento de la API.

### `Dockerfile`
Define la imagen de contenedor utilizada para ejecutar la aplicación.

### `deployment.yaml`
Define el `Deployment` de Kubernetes para la QR API.

### `service.yaml`
Expone la API mediante un `Service` de tipo `LoadBalancer`.

## Monitoreo

La aplicación fue observada desde Azure Monitor, utilizando las vistas habilitadas para el clúster:

- **Nodes**
- **Controllers**
- **Containers**

Esto permitió validar:
- estado de los nodos del clúster
- estado del controlador del despliegue
- estado de los contenedores
- correcto funcionamiento de la aplicación en AKS

## Comandos útiles

### Ver pods

```bash
kubectl get pods -l app=qr-api -o wide
```

### Ver servicios

```bash
kubectl get svc
```

### Ver logs de la QR API

```bash
kubectl logs -l app=qr-api --tail=50
```

### Reiniciar el deployment

```bash
kubectl rollout restart deployment qr-api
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

Se logró desplegar exitosamente una API REST propia en AKS que genera códigos QR dinámicamente, validando su funcionamiento mediante peticiones HTTP y comprobando su operación dentro del clúster de Kubernetes en Azure.