# DataScope — portfolio & evidence strategy

## Objetivo

Que una persona que visite el proyecto pueda identificar en pocos minutos qué problema resuelve, qué arquitectura se ha construido, qué decisiones se han tomado, cómo se valida la calidad y qué resultados se pueden explorar.

## Qué debe verse en el repositorio

1. **Producto:** problema, usuarios, alcance y límites con Skillmatch.
2. **Arquitectura:** diagrama del flujo end-to-end y justificación de tecnologías.
3. **Analytics Engineering:** modelos dbt por capas, tests, documentación y linaje.
4. **Data Engineering:** ingestas reproducibles, idempotencia, manejo de errores y metadatos de ejecución.
5. **Data Analytics:** preguntas de negocio, definiciones de métricas, análisis y conclusiones con limitaciones.
6. **Data Governance:** registro de fuentes, licencias, provenance y reglas de publicación.
7. **Backend/API:** OpenAPI, contratos, ejemplos y tests de integración.
8. **Visualización:** dashboard con filtros y preguntas claramente definidas.
9. **Operación:** CI, Docker, comandos de reproducción y reporte de calidad.

## Storytelling del dashboard

### Market Overview
- Cobertura por país, periodo, rol y fuente.
- Porcentaje de filas por tipo de evidencia.
- Última actualización y frescura.
- Calidad y limitaciones destacadas.

### Salary Explorer
- Distribuciones y percentiles por cohortes comparables.
- Comparación observados frente a bandas publicadas en vistas separadas.
- Tamaño de muestra y cobertura siempre visibles.
- No mostrar cifras sintéticas como si fueran mercado real.

### Role & Skills Explorer
- Roles y familias profesionales.
- Skills frecuentes por rol y seniority.
- Evolución temporal solo con histórico consistente.
- Mapa de coocurrencias sin inferir causalidad.

### Employer Intelligence (fase posterior)
- Dimensiones independientes y metodología explícita.
- Fecha, volumen de contribuciones y fuente.
- No publicar valoraciones con base insuficiente.

### Data Trust & Lineage
- Fuente → ingesta → transformación → mart → visualización/API.
- Tests fallidos y advertencias.
- Cobertura, frescura, fuente, tipo de evidencia y metodología.

## Evidencias que acompañarán cada sprint

- Captura del dashboard o demo.
- Diagrama actualizado.
- Tests ejecutados y resultado real.
- Un pequeño caso de uso y la decisión que permite tomar.
- Limitaciones, sesgos y trade-offs.
- Lista de habilidades demostradas por ese entregable.

## Ecosistema de portfolio

| Proyecto | Faceta principal | Evidencia transversal |
|---|---|---|
| DataScope | Analytics Engineering + Market Intelligence | dbt, SQL, calidad, gobierno, visualizaciones, API |
| Skillmatch | Producto de talento + backend + IA | matching, perfiles, procesos, experiencia de usuario |
| SkyCast | Data/API engineering | FastAPI, contratos, integración, operación |
| RASPAL_SCRAPER | Ingesta y extracción | automatización, scraping responsable, estructuración |
| CASE | AI workflow / decision engineering | validación, control, human-in-the-loop |
| AsesorIA | RAG aplicado | recuperación, grounding, evaluación y abstención |
| DashLogistics | BI y modelado de negocio | KPIs, ETL, visualización y semántica de datos |
| NetTension | Analítica de datos públicos | ETL, DuckDB, análisis y storytelling |

## Faceta que podría faltar

**Product Analytics & Experimentation**. A medio plazo, un pequeño laboratorio de analítica de producto con eventos sintéticos o anonimizados puede demostrar funnels, cohortes, retención, métricas de activación, diseño de experimentos A/B, potencia estadística y guardrails. No hace falta abrir ese proyecto ahora: primero DataScope y Skillmatch deben proporcionar un caso de uso real y medible.
