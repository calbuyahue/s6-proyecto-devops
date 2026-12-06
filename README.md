
# Catálogo de Documentos Internos

Proyecto académico de DevOps para la Unidad 2 de IACC.

## Descripción
Aplicación web local que permite consultar un catálogo simulado de documentos administrativos y comprobar el estado del servicio.

## Tecnologías
- HTML, CSS y JavaScript para la interfaz.
- Nginx para servir la página y comunicarla con la API.
- Python Flask para entregar los documentos.
- Docker y Docker Compose para ejecutar los servicios.
- GitHub Actions para automatizar construcción, pruebas y validación.

## Requisitos
- Docker Desktop instalado y funcionando.
- Docker Compose habilitado.
- Git para descargar el repositorio.

## Instalación
1. Clonar el repositorio:
   git clone https://github.com/calbuyahue/s6-proyecto-devops.git

2. Entrar a la carpeta:
   cd s6-proyecto-devops

3. Copiar .env.example a .env y mantener APP_ENV=local.

4. Validar la configuración:
   docker compose config -q

5. Construir e iniciar:
   docker compose up -d --build

## Verificación
- Página web: http://localhost:8080
- Documentos: http://localhost:8080/api/documentos
- Estado: http://localhost:8080/health

Comprobar los contenedores:
docker compose ps

Revisar los registros:
docker compose logs api
docker compose logs frontend

## Pruebas
Instalar las dependencias:
python -m pip install -r api/requirements.txt

Ejecutar las pruebas:
python -m pytest api/tests

## Detención
docker compose down

## Seguridad
La API utiliza una red interna de Docker Compose y no publica directamente su puerto 5000. El archivo .env está excluido del repositorio mediante .gitignore. Solo se publica .env.example con valores ficticios.

## Integración continua
El workflow .github/workflows/ci-pipeline.yml ejecuta automáticamente las pruebas, construye las imágenes, valida Docker Compose y muestra un despliegue simulado cuando se realiza un push o Pull Request hacia main.
