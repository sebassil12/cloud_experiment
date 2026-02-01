# Devynix Cloud Experiment: Monolith vs. Microservices Benchmark

Este proyecto tiene como objetivo analizar y comparar el rendimiento, consumo de recursos y latencia entre dos arquitecturas de software clásicas: **Monolito Modular** y **Microservicios**.

El experimento simula un entorno de aplicación Real Estate ("Devynix") bajo ambas arquitecturas, utilizando Docker y Docker Compose para la orquestación y aislamiento de los escenarios.

## 📋 Descripción del Proyecto

El repositorio contiene el código fuente y la configuración necesaria para desplegar dos escenarios de prueba distintos para realizar benchmarks de rendimiento.

### Escenario 1: Monolito Modular
Una aplicación Python unificada que maneja todas las responsabilidades del negocio, conectada a una única base de datos PostgreSQL.
*   **Servicios**: `monolith-app`, `monolith-db`
*   **Características**: Despliegue simple, latencia de red interna mínima, acoplamiento alto.

### Escenario 2: Microservicios
El sistema se descompone en servicios especializados que se comunican entre sí.
*   **Servicios**:
    *   `api`: Servicio principal que expone los endpoints.
    *   `scraper`: Servicio encargado de la recolección de datos (web scraping).
    *   `microservices-db`: Base de datos dedicada para este entorno.
*   **Características**: Escalabilidad independiente, mayor complejidad operativa, latencia de red entre servicios.

## 🚀 Requisitos Previos

*   **Docker** (v20.10+)
*   **Docker Compose** (v2.0+)
*   **Python** 3.10+ (para análisis de resultados local, opcional)

## 🛠️ Instalación y Uso

El proyecto utiliza **Docker Compose Profiles** para manejar los dos escenarios en un solo archivo `docker-compose-lab.yml`.

### 1. Clonar el repositorio
```bash
git clone <url-del-repositorio>
cd cloud_experiment
```

### 2. Ejecutar Escenario Monolito
Para levantar la arquitectura monolítica:

```bash
docker compose -f docker-compose-lab.yml --profile monolith up --build
```

Esto iniciará los contenedores `monolith_app` y `monolith_db`.

### 3. Ejecutar Escenario Microservicios
Para levantar la arquitectura de microservicios:

```bash
docker compose -f docker-compose-lab.yml --profile microservices up --build
```

Esto iniciará los contenedores `api-service`, `scraper-service` y `postgres-db`.

### 4. Detener los servicios
Para detener y eliminar los contenedores de cualquier perfil activo:

```bash
docker compose -f docker-compose-lab.yml --profile monolith --profile microservices down
```

## 📊 Benchmarks y Resultados

El proyecto incluye scripts y configuraciones para medir métricas clave como:
*   Uso de CPU y Memoria por contenedor.
*   Latencia de respuesta.
*   Tiempos de procesamiento de pipelines.

Los resultados de las pruebas se almacenan en archivos CSV para su posterior análisis:
*   `resultados_monolith.csv`: Métricas de rendimiento del monolito.
*   `resultados_microservicios_latencia.csv`: Métricas de latencia y consumo de los microservicios.

## 📂 Estructura del Proyecto

```text
cloud_experiment/
├── devynix_benchmark/       # Código fuente del Monolito y scripts de benchmark
│   ├── main.py              # Punto de entrada del pipeline
│   └── ...
├── devynix_microservices/   # Código fuente de los Microservicios
│   ├── api/                 # Servicio API
│   └── scraper/             # Servicio Scraper
├── docker-compose-lab.yml   # Orquestación de contenedores (ambos perfiles)
├── measure_metrics.sh       # Script auxiliar para captura de métricas
└── *.csv                    # Archivos de resultados generados
```

## 📝 Notas Adicionales

*   Asegúrate de que los puertos `5432` (Postgres) y `8000` (API) estén libres en tu máquina anfitriona antes de ejecutar los contenedores.
*   La configuración de base de datos (usuario/password) se encuentra definida en el archivo `docker-compose-lab.yml` como variables de entorno.

---
**Author**: Sebastian
**Last Update**: Enero 2026
