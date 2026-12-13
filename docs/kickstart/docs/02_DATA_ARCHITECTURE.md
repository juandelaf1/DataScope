# DataScope — arquitectura objetivo

## Arquitectura lógica

```mermaid
flowchart TD
  A[Fuentes públicas, oficiales y licenciadas] --> B[Ingestion connectors]
  B --> C[Raw / immutable landing]
  C --> D[Staging: schema + provenance]
  D --> E[Intermediate: standardisation + entity resolution]
  E --> F[Analytics marts]
  F --> G[Data quality, lineage, freshness]
  G --> H[Data products / API]
  H --> I[Skillmatch]
  H --> J[Dashboard / portfolio demo]
```

## Capas

### 1. Sources & registry
Inventario con propietario, URL, licencia, términos, fecha de consulta, cobertura, granularidad, frecuencia, límites y estado de aprobación. Una fuente no se utiliza externamente hasta que su estado permita ese uso.

### 2. Ingestion
Conectores Python idempotentes. Conservar datos originales solo cuando esté permitido. Cada ejecución debe generar `run_id`, fuente, hora UTC, versión del conector, estado, registros leídos/aceptados/rechazados y motivo de fallo.

### 3. Raw / landing
Datos inmutables o snapshots versionados cuando la licencia lo permita. Cuando no sea posible conservar el raw, almacenar solo los metadatos y agregados permitidos.

### 4. Staging
dbt staging: renombrado, tipado, parsing, normalización elemental y columnas técnicas. No aplicar todavía lógica de negocio compleja.

### 5. Intermediate
Resolución de entidades, deduplicación, taxonomías, conversión monetaria, armonización de periodos y clasificación explícita del tipo de observación.

### 6. Marts
- `mart_salary_benchmarks`
- `mart_role_catalog`
- `mart_role_skill_demand`
- `mart_skill_trends`
- `mart_job_market_trends`
- `mart_employer_intelligence` (solo después de aprobar fuentes)
- `mart_data_coverage_quality`

### 7. Data quality & governance
Tests dbt/Python; contratos; frescura; linaje; source attribution; auditoría de transformaciones; reglas de agregación mínima y supresión de grupos pequeños.

### 8. Data products
FastAPI con Pydantic, OpenAPI, versionado `/api/v1`, health/readiness, pruebas de contrato y consumidor de ejemplo. Dashboard Streamlit/Plotly para análisis humano.

## Stack por etapas

| Capacidad | Tecnología inicial | Justificación |
|---|---|---|
| Ingesta y normalización | Python + pandas | Reutiliza el código existente |
| Analítica local | DuckDB | Reproducible, ligero y adecuado al volumen inicial |
| Transformaciones declarativas | dbt Core + dbt-duckdb | Staging/intermediate/marts, tests y documentación |
| Calidad | dbt tests + pytest | Reglas simples y comprobables; ampliar si se justifica |
| API | FastAPI + Pydantic | Contratos tipados y OpenAPI |
| Visualización | Streamlit + Plotly | Dashboard interactivo y capturas para portfolio |
| Automatización | GitHub Actions | CI y ejecución programada cuando haya política de fuentes estable |
| Entorno | Docker | Reproducibilidad |

No añadir Airflow, Spark, Kafka, Kubernetes o cloud gestionado hasta que existan requisitos de volumen, operación o colaboración que lo justifiquen.

## Convenciones de modelado

- Nombres en `snake_case`.
- IDs surrogate/canónicos estables separados de etiquetas.
- Timestamps en UTC; fechas de negocio explícitas.
- Salarios normalizados conservando el valor original, moneda, periodo, base bruta/neta y método de conversión.
- No sobrescribir la observación original con una estimación.
- Los marts deben exponer las dimensiones que determinan la comparabilidad.

## Decisiones que requieren ADR

- Estrategia de repositorio independiente.
- Estrategia de snapshots y conservación de datos.
- Modelo canónico de salarios y observaciones.
- Taxonomía de roles y skills.
- Definición del confidence/quality score.
- Contratos y política de versionado de API.
- Criterios de privacidad y tamaño mínimo para agregaciones.
