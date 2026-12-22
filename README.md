# Diseño y Consulta de Base de Datos NoSQL

En el contexto de un sistema de gestión de inventario para una tienda en línea, debes seleccionar la clave de partición adecuada para una base de datos NoSQL y realizar consultas eficientes. La base de datos almacenará información sobre productos, incluyendo nombre, precio, stock y categoría. Debes asegurar que las consultas sean eficientes y escalables, considerando el crecimiento del catálogo de productos.

## Informacion General

| Campo | Valor |
|-------|-------|
| **Tema** | Creación de bases de datos NoSQL |
| **Nivel** | advanced-l2 |
| **Tipo** | practical |
| **Tiempo estimado** | 8 horas |

## Fases del Reto

### Fase 0: Configuración del Proyecto

**Objetivo:** Tener el proyecto base del reto funcionando en tu máquina: clonar el repositorio, instalar las herramientas y ejecutar el comando de verificación antes de empezar a practicar.

**Tiempo estimado:** 15-30 minutos

**Instrucciones:**

- Instala las herramientas para ejecutar el proyecto: Python 3.10+ y pip · Terraform 1.5+.
- Clona el repositorio del reto (el enlace viene en la entrega del reto y en la sección "Repositorio del Proyecto" del PDF) y ábrelo en tu IDE.
- Instala las dependencias y ejecuta `(cd api && pip install -r requirements.txt && python -m compileall -q app && python -c "import app") && (cd data && pip install -r requirements.txt && pytest -q) && docker compose config -q` en la raíz del repositorio.
- Si el comando falla, revisa el mensaje: puede deberse a bloques de práctica (`TODO(reto)`) todavía vacíos; el resto del repositorio no debería romperlo.
- Ubica los archivos de práctica: son los que contienen `TODO(reto)` (búscalos en el repositorio). Lee el README.md y el AGENTS.md antes de empezar.

**Entregable:** Ejecuta `(cd api && pip install -r requirements.txt && python -m compileall -q app && python -c "import app") && (cd data && pip install -r requirements.txt && pytest -q) && docker compose config -q`; debe terminar sin errores. Si falla, revisa el mensaje antes de tocar código.

<details>
<summary>Pistas de conocimiento</summary>

- Los archivos con `TODO(reto)` son el ejercicio: el resto del repositorio ya está resuelto y no hace falta tocarlo.
- Si el comando de verificación falla, revisa la versión de las herramientas instaladas antes de modificar código.
- AGENTS.md describe el reto, el comando de verificación y las reglas del repositorio.

</details>

### Fase 1: Selección de Clave de Partición

**Objetivo:** Identificar y justificar la clave de partición adecuada para la base de datos NoSQL.

**Tiempo estimado:** 2 horas

**Instrucciones:**

- Analiza los requisitos del sistema de inventario y las características de los datos almacenados.
- Evalúa diferentes opciones para la clave de partición y justifica tu elección basándote en la escalabilidad y eficiencia de las consultas.

**Entregable:** Documento que describe la clave de partición seleccionada y la justificación de la elección.

<details>
<summary>Pistas de conocimiento</summary>

- Considera el crecimiento del catálogo de productos y la distribución de las consultas.
- Evalúa el impacto de la elección de la clave de partición en la distribución de los datos y el rendimiento de las consultas.

</details>

### Fase 2: Implementación de la Estructura de Datos

**Objetivo:** Implementar la estructura de datos en MongoDB utilizando la clave de partición seleccionada.

**Tiempo estimado:** 3 horas

**Instrucciones:**

- Implementar el recurso `mongodbatlas_cluster` y `mongodbatlas_database_user` en el módulo `data`.
- Declarar la colección con su clave de partición en `modules/data/orders_collection.tf` usando `mongodbatlas_custom_db_role` y `mongodbatlas_custom_collection`.
- Validar la estructura mediante un plan de Terraform que verifique la creación de la colección con los índices correctos.

**Entregable:** Colección MongoDB con índices y esquema validado, provisionada mediante Terraform.

<details>
<summary>Pistas de conocimiento</summary>

- Utiliza pymongo para interactuar con MongoDB.
- Considera la distribución de los datos y el rendimiento de las consultas al implementar la estructura de datos.

</details>

### Fase 3: Realización de Consultas

**Objetivo:** Realizar consultas eficientes sobre la base de datos NoSQL.

**Tiempo estimado:** 3 horas

**Instrucciones:**

- Realiza consultas sobre la base de datos para obtener información sobre los productos.
- Asegura que las consultas sean eficientes y escalables.

**Entregable:** Conjunto de consultas eficientes sobre la base de datos NoSQL.

<details>
<summary>Pistas de conocimiento</summary>

- Utiliza índices para mejorar el rendimiento de las consultas.
- Considera la distribución de los datos y el crecimiento del catálogo de productos al realizar las consultas.

</details>

## Dimensiones Evaluadas

- **queEs**: ¿Qué es una clave de partición en una base de datos NoSQL y por qué es importante?
- **paraQueSirve**: ¿Para qué sirve la clave de partición seleccionada en el contexto del sistema de inventario?
- **comoSeUsa**: ¿Cómo se utiliza la clave de partición para realizar consultas eficientes en MongoDB?
- **erroresComunes**: ¿Cuáles son los errores comunes al seleccionar una clave de partición y cómo se pueden evitar?
- **queDecisionesImplica**: ¿Qué decisiones implica la selección de la clave de partición en términos de escalabilidad y eficiencia de las consultas?

## Criterios de Evaluacion

- Selección justificada de la clave de partición.
- Implementación correcta de la estructura de datos en MongoDB.
- Realización de consultas eficientes sobre la base de datos NoSQL.

## Mapa de fases

La **Fase 0** es clonar el repositorio, instalar dependencias y correr las pruebas de aceptacion: todas fallan porque la logica de cada pieza esta pendiente.

| Fase | Pieza (skill) | Archivo:simbolo | Criterios | Prueba | Comando |
|------|---------------|-----------------|-----------|--------|---------|
| f1 — Selección de Clave de Partición | Selección de clave de partición basada en patrones de acceso | `data/src/transform/partition_key_evaluator.py:PartitionKeySelector` | Se documenta la clave de partición seleccionada con justificación técnica basada en patrones de acceso.; Se evalúan al menos dos alternativas de clave de partición y se descartan con argumentos técnicos.; Se identifican casos de borde en la distribución de datos con la clave seleccionada.; Se valida que la clave seleccionada evita hot partitions en escenarios de alta carga. | `data/tests/acceptance/test_f1.py` | `cd data && python -m pytest -q tests/acceptance/test_f1.py` |
| f2 — Implementación de la Estructura de Datos | Definición de colección con clave de partición en MongoDB Atlas | `data/modules/mongodbatlas/collection.tf:mongodbatlas_custom_collection.orders` | La colección se crea con la clave de partición documentada en f1.; Los índices secundarios necesarios para las consultas de f3 están definidos.; El esquema de la colección incluye validaciones para evitar datos inconsistentes. | `data/tests/acceptance/test_f2.py` | `cd data && python -m pytest -q tests/acceptance/test_f2.py` |
| f2 — Implementación de la Estructura de Datos | Definición de roles de consulta para optimizar acceso | `data/modules/mongodbatlas/role.tf:mongodbatlas_custom_db_role.query_role` | La colección se crea con la clave de partición documentada en f1.; Los índices secundarios necesarios para las consultas de f3 están definidos.; El esquema de la colección incluye validaciones para evitar datos inconsistentes. | `data/tests/acceptance/test_f2.py` | `cd data && python -m pytest -q tests/acceptance/test_f2.py` |
| f3 — Realización de Consultas | Consultas eficientes utilizando la clave de partición | `api/app/application/services.py:OrderQueryService` | Las consultas utilizan la clave de partición para maximizar eficiencia.; Se implementan consultas con filtros compuestos que aprovechan índices secundarios.; Se manejan casos de error al consultar datos inexistentes o con filtros inválidos.; Se valida que las consultas escalan bajo carga con la clave de partición seleccionada. | `api/tests/acceptance/test_f3.py` | `cd api && python -m pytest -q tests/acceptance/test_f3.py` |
| f3 — Realización de Consultas | Implementación de repositorio con consultas optimizadas para MongoDB | — | Las consultas utilizan la clave de partición para maximizar eficiencia.; Se implementan consultas con filtros compuestos que aprovechan índices secundarios.; Se manejan casos de error al consultar datos inexistentes o con filtros inválidos.; Se valida que las consultas escalan bajo carga con la clave de partición seleccionada. | `api/tests/acceptance/test_f3.py` | `cd api && python -m pytest -q tests/acceptance/test_f3.py` |

## Pruebas de aceptacion

Las pruebas de aceptacion (columna "Prueba" de la tabla) son de **solo lectura**: definen que significa "listo". No las edites, no las borres y no les agregues `skip`; lo que se resuelve es el codigo de cada pieza.

## Mapa de componentes

El repo tiene una carpeta por componente. Cada uno se instala y verifica dentro de la suya.

| Componente | Carpeta | Rol | Capa | Track | Tecnologias |
|---|---|---|---|---|---|
| `api` | `api/` | practice | server | Python | MongoDB |
| `data` | `data/` | chapter, support | data | Ingeniero de datos | - |
| `infra-local` | (raiz) | support | infra | Compose local | MongoDB |

## Orden de arranque

1. `docker compose up -d` (en la raiz) — levanta la infraestructura local.
2. `cd api && pip install -r requirements.txt && python -m compileall -q app && python -c "import app"` — componente `api` (practice).
3. `cd data && pip install -r requirements.txt && pytest -q` — componente `data` (chapter, support).

### Contratos entre componentes

- `api` expone http (api: http://localhost:8000):
  - `GET /products`
  - `GET /products/{id}`
  - `GET /orders/user/{user_id}`
  - `GET /orders?start_date={start_date}&end_date={end_date}`

## Herramientas

- **Python - pymongo**: Tecnologia pedida para este reto: forma parte del stack con el que se resuelve el ejercicio.

## Verificacion

Ejecuta este comando; debe terminar sin errores. Si falla, revisa el mensaje antes de tocar codigo:

```bash
(cd api && pip install -r requirements.txt && python -m compileall -q app && python -c "import app") && (cd data && pip install -r requirements.txt && pytest -q) && docker compose config -q
```

---

*Reto generado automaticamente por Challenge Generator - Pragma*
