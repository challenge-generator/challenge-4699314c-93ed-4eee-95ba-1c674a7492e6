# Pipeline ETL para Gestión de Inventario

Este proyecto implementa un pipeline ETL que extrae datos de productos y órdenes desde una API REST, los transforma aplicando reglas de calidad y los carga en MongoDB Atlas.

## Estructura del Proyecto

```
├── README.md                    # Este archivo
├── requirements.txt             # Dependencias Python
├── conf/
│   └── config.yaml             # Configuración por ambiente
├── src/
│   ├── extract/                # Lectura de fuentes de datos
│   ├── transform/              # Transformaciones y reglas de calidad
│   │   ├── models.py           # Modelos Pydantic
│   │   └── partition_key_evaluator.py  # Evaluador de claves de partición
│   └── load/                   # Escritura a MongoDB Atlas
├── modules/
│   └── mongodbatlas/           # Terraform para infraestructura
│       ├── collection.tf       # Definición de colecciones
│       └── role.tf             # Roles y permisos
└── tests/
    ├── test_partition_key_evaluator.py  # Tests unitarios
    └── acceptance/             # Pruebas de aceptación por fase
```

## Requisitos

- Python 3.13+
- Terraform 1.0+
- MongoDB Atlas (cuenta configurada)

## Instalación

```bash
pip install -r requirements.txt
```

## Configuración

1. Copiar `conf/config.yaml` y ajustar las variables de entorno:
   - `MONGODB_URI`: Connection string de MongoDB Atlas
   - `API_BASE_URL`: URL de la API fuente (default: http://localhost:8000)

2. Configurar Terraform:
   ```bash
   cd modules/mongodbatlas
   terraform init
   terraform plan -var="project_id=TU_PROJECT_ID"
   terraform apply -var="project_id=TU_PROJECT_ID"
   ```

## Ejecución del Pipeline

### Modo desarrollo (sin Terraform)

```bash
python -m src.extract.extractor
python -m src.transform.transformer
python -m src.load.loader
```

### Verificación

```bash
pytest -q
```

## Capas del Pipeline

- **extract**: Consume la API REST de productos y órdenes
- **transform**: Aplica validaciones de esquema y reglas de calidad
- **load**: Escribe en MongoDB Atlas con la estructura definida en Terraform

## Decisiones de Diseño

Las decisiones de partición y esquemas están documentadas en los archivos de código y en la documentación de Terraform. Los patrones de acceso a datos guían la selección de claves de partición.