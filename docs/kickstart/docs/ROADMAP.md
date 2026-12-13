# Roadmap DataScope

| Fase | Entrega | Incluye | Criterio de salida |
|---|---|---|---|
| S0 | Independent Product Foundation | auditoría, repositorio independiente, límites Skillmatch, source registry, ADRs | alcance, autoría, licencias y arquitectura documentados |
| S1 | Data Trust Foundation | provenance, tipado de observaciones, reglas de publicación, tests de calidad | se conoce origen y tipo de todos los registros publicables |
| S2 | Analytics Engineering Foundation | dbt project funcional, staging/intermediate/marts, documentación y CI | `dbt build` reproducible y tests verdes |
| S3 | Spain Salary & Role Intelligence | benchmarks, taxonomía, seniority, geografía, cobertura | producto salarial validado y segmentado por tipo de dato |
| S4 | Skills & Job Market Intelligence | role-skill demand, tendencias, coocurrencias | métricas reproducibles, fuente autorizada e histórico comparable |
| S5 | Employer Intelligence | entidades empresa e indicadores autorizados | metodología, derechos, muestras y sesgos documentados |
| S6 | API & Skillmatch Integration | FastAPI, schemas, contract tests, cliente de ejemplo | Skillmatch puede consumir sin acoplarse al almacenamiento interno |
| S7 | Portfolio & Operations | dashboard, screenshots, observabilidad, demo y case study | visitante puede explorar y reproducir resultados |

## Sprint 0 — trabajo concreto

1. Inventariar scripts, notebooks, datos, dashboard, dbt, tests, workflows, Docker y documentación.
2. Clasificar activos `keep/adapt/exclude/review` y documentar procedencia.
3. Preparar nuevo repo sin historial de fork, sin perder atribución ni avisos de licencia.
4. Escribir contratos de dominio y de datos iniciales.
5. Crear un registro de fuentes con estados explícitos; no asumir permisos.
6. Definir taxonomía inicial y corregir el tratamiento de Analytics Engineer en un cambio independiente con tests.
7. Preparar la separación de datos sintéticos frente a evidencia observada/publicada.
8. Auditar el cálculo PPP y etiquetarlo como proxy hasta disponer de una medida PPP oficial compatible.
9. Definir primera visualización de cobertura y calidad.

## Fuera de alcance de S0

- Añadir diez países.
- Construir un scraper nuevo para Glassdoor/LinkedIn.
- Publicar reseñas de empresas.
- Entrenar modelos predictivos salariales.
- Crear un score único de confianza sin metodología validada.
- Implementar matching, perfiles o ATS dentro de DataScope.
