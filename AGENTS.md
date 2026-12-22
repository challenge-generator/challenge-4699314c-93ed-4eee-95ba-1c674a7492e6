# AGENTS.md

Instrucciones para el agente de IA que abra este repositorio (Claude Code, Cursor, Codex, Copilot, Gemini). Se cargan solas: no hay que pegar nada en ningun chat.

## Que es este repositorio

Es el codigo base de un reto de aprendizaje de Pragma: **Diseño y Consulta de Base de Datos NoSQL**.

| | |
|---|---|
| Tema | Creación de bases de datos NoSQL |
| Nivel | advanced-l2 |
| Chapter | Ciencia de Datos — Ingeniero de Datos |
| Especialidad | Python |
| Stack | Python / FastAPI |
| Patron arquitectonico | capas estándar con repositorio |
| Tiempo estimado | 8 horas |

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

## Receta del stack

Esqueleto obligatorio:

- `pyproject.toml o requirements.txt en la raiz`
- `app/main.py con la instancia de FastAPI`
- `app/domain con entidades y puertos (Protocol o ABC)`
- `app/application con casos de uso`
- `app/infrastructure con repositorios y routers`

Dependencias:

- fastapi ==0.162.4
- uvicorn ==0.54.0
- pydantic ==2.14.3
- pytest ==9.2.0
- httpx ==0.28.1
- motor ==3.7.1
- pymongo ==4.20.3

## Tu tarea

Dejar este proyecto en estado **verificable**: que el comando de verificacion corra sin errores. Escribi los archivos en disco, en este repositorio. No generes ZIPs ni archivos adjuntos.

En orden:

1. Segui el orden de arranque del mapa de componentes (infraestructura local primero) y corre `(cd api && pip install -r requirements.txt && python -m compileall -q app && python -c "import app") && (cd data && pip install -r requirements.txt && pytest -q) && docker compose config -q` desde la raiz: mira que falla.
2. Completa lo que falte de la lista de abajo: manifiesto de dependencias, punto de entrada, capa de interfaz y las capas del patron declarado.
3. Arregla SOLO los errores que impiden compilar o arrancar.
4. Volve a correr `(cd api && pip install -r requirements.txt && python -m compileall -q app && python -c "import app") && (cd data && pip install -r requirements.txt && pytest -q) && docker compose config -q` hasta que pase.
5. Pará ahí.

## Regla dura: las fases son trabajo del humano

**PROHIBIDO implementar los entregables de las fases.** El valor del reto esta en que la persona los resuelva. Tu trabajo es que tenga un proyecto que arranca; el hueco pedagogico se queda como esta.

No resuelvas nada de esto:

- **Fase 1 — Selección de Clave de Partición**: Documento que describe la clave de partición seleccionada y la justificación de la elección.
- **Fase 2 — Implementación de la Estructura de Datos**: Colección MongoDB con índices y esquema validado, provisionada mediante Terraform.
- **Fase 3 — Realización de Consultas**: Conjunto de consultas eficientes sobre la base de datos NoSQL.

Distincion operativa:

- **Arreglar** (si): import faltante, tipo que no existe, dependencia sin declarar, error de sintaxis, archivo referenciado que no existe.
- **No tocar** (no): logica de negocio incompleta, validaciones ausentes, secretos hardcodeados, APIs deprecadas que funcionan, concurrencia insegura, patrones mejorables. Eso es lo que la persona tiene que encontrar.

## Superficie de practica (NO completes)

Estos archivos SON el ejercicio de la persona. No los implementes; deja stubs. No toques la logica que el reto pide completar.

- [ ] `api/app/application/services.py` — La pieza p4 (fase f3) vive aqui: este archivo es su unico dueno (blueprint v2).
- [ ] `data/src/transform/partition_key_evaluator.py` — La pieza p1 (fase f1) vive aqui: este archivo es su unico dueno (blueprint v2).
- [ ] `data/modules/mongodbatlas/collection.tf` — La pieza p2 (fase f2) vive aqui: este archivo es su unico dueno (blueprint v2).
- [ ] `data/modules/mongodbatlas/role.tf` — La pieza p3 (fase f2) vive aqui: este archivo es su unico dueno (blueprint v2).

## Mapa de fases

La **Fase 0** es clonar el repositorio, instalar dependencias y correr las pruebas de aceptacion: todas fallan porque la logica de cada pieza esta pendiente.

| Fase | Pieza (skill) | Archivo:simbolo | Criterios | Prueba | Comando |
|------|---------------|-----------------|-----------|--------|---------|
| f1 — Selección de Clave de Partición | Selección de clave de partición basada en patrones de acceso | `data/src/transform/partition_key_evaluator.py:PartitionKeySelector` | Se documenta la clave de partición seleccionada con justificación técnica basada en patrones de acceso.; Se evalúan al menos dos alternativas de clave de partición y se descartan con argumentos técnicos.; Se identifican casos de borde en la distribución de datos con la clave seleccionada.; Se valida que la clave seleccionada evita hot partitions en escenarios de alta carga. | `data/tests/acceptance/test_f1.py` | `cd data && python -m pytest -q tests/acceptance/test_f1.py` |
| f2 — Implementación de la Estructura de Datos | Definición de colección con clave de partición en MongoDB Atlas | `data/modules/mongodbatlas/collection.tf:mongodbatlas_custom_collection.orders` | La colección se crea con la clave de partición documentada en f1.; Los índices secundarios necesarios para las consultas de f3 están definidos.; El esquema de la colección incluye validaciones para evitar datos inconsistentes. | `data/tests/acceptance/test_f2.py` | `cd data && python -m pytest -q tests/acceptance/test_f2.py` |
| f2 — Implementación de la Estructura de Datos | Definición de roles de consulta para optimizar acceso | `data/modules/mongodbatlas/role.tf:mongodbatlas_custom_db_role.query_role` | La colección se crea con la clave de partición documentada en f1.; Los índices secundarios necesarios para las consultas de f3 están definidos.; El esquema de la colección incluye validaciones para evitar datos inconsistentes. | `data/tests/acceptance/test_f2.py` | `cd data && python -m pytest -q tests/acceptance/test_f2.py` |
| f3 — Realización de Consultas | Consultas eficientes utilizando la clave de partición | `api/app/application/services.py:OrderQueryService` | Las consultas utilizan la clave de partición para maximizar eficiencia.; Se implementan consultas con filtros compuestos que aprovechan índices secundarios.; Se manejan casos de error al consultar datos inexistentes o con filtros inválidos.; Se valida que las consultas escalan bajo carga con la clave de partición seleccionada. | `api/tests/acceptance/test_f3.py` | `cd api && python -m pytest -q tests/acceptance/test_f3.py` |
| f3 — Realización de Consultas | Implementación de repositorio con consultas optimizadas para MongoDB | — | Las consultas utilizan la clave de partición para maximizar eficiencia.; Se implementan consultas con filtros compuestos que aprovechan índices secundarios.; Se manejan casos de error al consultar datos inexistentes o con filtros inválidos.; Se valida que las consultas escalan bajo carga con la clave de partición seleccionada. | `api/tests/acceptance/test_f3.py` | `cd api && python -m pytest -q tests/acceptance/test_f3.py` |

## Pruebas de aceptacion y ubicacion de la logica

Las pruebas de aceptacion (columna "Prueba" de la tabla) son de **solo lectura**: definen que significa "listo". No las edites, no las borres y no les agregues `skip`; lo que se resuelve es el codigo de cada pieza.

La logica de cada pieza va en su archivo; no la muevas a otro.

## Lo que falta y tenes que completar

Referencias no verificadas para: .py. El analisis estatico no cubre esos lenguajes: que no se haya listado nada NO garantiza que no haya referencias colgando. Corre el comando de verificacion para encontrarlas.

### 1. Boilerplate del stack (1)

Sin esto el proyecto no compila ni arranca. **Es tu trabajo crearlo**, y no toca nada de lo pedagogico: es andamiaje del stack.

- [ ] **api/app/__init__.py** — Sin __init__.py, app no es un paquete importable y "import app.main" falla.

### 2. Referencias colgando (1)

Salieron de un analisis estatico del codigo que SI esta en el repo. Cada una rompe la compilacion:

- [ ] `api/app/api/routes.py` — `MongoDBClient.get`
      Se invoca `get` sobre `MongoDBClient`, pero esa clase no declara ese metodo. Agregalo con su implementacion real, o usa uno de los que si declara.

### Presentes (24)

- `api/main.py`
- `api/requirements.txt`
- `api/app/domain/models.py`
- `api/app/domain/ports.py`
- `api/app/infrastructure/mongodb_client.py`
- `api/app/application/services.py`
- `api/tests/acceptance/test_f3.py`
- `api/app/infrastructure/repositories.py`
- `api/app/api/routes.py`
- `api/tests/test_order_query_service.py`
- `api/tests/test_mongodb_repository.py`
- `data/requirements.txt`
- `data/src/transform/models.py`
- `data/src/transform/partition_key_evaluator.py`
- `data/modules/mongodbatlas/collection.tf`
- `data/modules/mongodbatlas/role.tf`
- `data/tests/acceptance/test_f2.py`
- `data/tests/acceptance/test_f1.py`
- `data/conf/config.yaml`
- `data/README.md`
- `data/tests/test_partition_key_evaluator.py`
- `docker-compose.yml`
- `infra-local/README.md`
- `infra-local/mongo/init.js`

### Capas del patron declarado

Son las capas que la propuesta arquitectonica plantea, marcadas segun existan hoy en el repo. Orientan donde poner el codigo nuevo; no son una condicion para compilar.

- `api` (presente)
- `api/app/domain` (presente)
- `api/app/application` (presente)
- `api/app/infrastructure` (presente)
- `api/app/api` (presente)
- `data` (presente)
- `data/src/extract` (ausente)
- `data/src/transform` (presente)
- `data/src/load` (ausente)
- `data/conf` (presente)
- `data/tests` (presente)
- `data/modules/mongodbatlas` (presente)

## Verificacion

```bash
(cd api && pip install -r requirements.txt && python -m compileall -q app && python -c "import app") && (cd data && pip install -r requirements.txt && pytest -q) && docker compose config -q
```

El comando tiene que pasar SIN implementar los archivos de la superficie de practica: solo andamiaje.

Ese comando pasando es la definicion de "terminado" para vos.

## Convenciones que tenes que respetar

- Un solo ecosistema: no declares librerias de otro lenguaje ni mezcles gestores de paquetes.
- Toda libreria que uses tiene que estar declarada en el manifiesto de dependencias.
- Todo import declarado tiene que usarse; todo tipo usado tiene que existir o venir de una dependencia declarada.
- Cada componente vive en su carpeta: instala y compila dentro de ella, y no muevas archivos entre componentes.
- Respeta los contratos entre componentes (endpoints, topics) tal como estan declarados en el mapa de componentes.
- El patron es **capas estándar con repositorio**: los contratos (interfaces, puertos) los define la capa interna y los implementa la externa, nunca al revés.
- Los archivos que crees llevan implementacion real, no stubs: sin `TODO`, sin cuerpos vacios, sin `// getters y setters`.

## Contexto del candidato

Sirve para calibrar el nivel del codigo, no para resolver las fases.

- Perfil: Chapter Ciencia de Datos, Especialidad Ingeniero de Datos, Tecnología MongoDB, Advanced L2
- Brecha que el reto ataca: Selecciona la clave partición adecuada para bases de datos NoSQL y extraer información de ellas.

---

*Generado por Challenge Generator — Pragma. `README.md` tiene el enunciado completo del reto para la persona. `PROMPT_MEJORA.md` es la variante para pegar en un chat, si se prefiere ese flujo.*
