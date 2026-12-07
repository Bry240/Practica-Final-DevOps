# Práctica Final DevOps – CI/CD

## Objetivo

Implementar un pipeline de integración y despliegue continuo utilizando GitHub Actions, Docker Hub y Render, incluyendo la ejecución automatizada de pruebas unitarias.

## Tecnologías utilizadas

- Python
- Flask
- Pytest
- Docker
- Docker Hub
- GitHub Actions
- Render

## Instalación de dependencias

```bash
pip install -r requirements.txt
```

## Ejecutar aplicación

```bash
python app.py
```

## Ejecutar pruebas unitarias

```bash
python -m pytest -v
```

## Ejecutar con Docker

```bash
docker build -t practica-final-devops .
docker run -d -p 8080:8080 practica-final-devops
```

## Pipeline CI/CD

Cada vez que se realiza un push a la rama main, GitHub Actions ejecuta automáticamente las siguientes tareas:

1. Instalar dependencias.
2. Ejecutar las pruebas unitarias.
3. Construir la imagen Docker.
4. Publicar la imagen en Docker Hub.
5. Solicitar el despliegue de la aplicación en Render.

## Enlaces

- Repositorio: https://github.com/Bry240/Practica-Final-DevOps
- Docker Hub: https://hub.docker.com/r/bry124/practica-final-devops
- Producción: [https://practica-final-devops-upfu.onrender.com]