# DataScope ↔ Skillmatch — límites funcionales y contrato de dominio

## Principio rector

**DataScope describe el mercado. Skillmatch interpreta ese contexto para una persona, una vacante o un proceso de selección.**

| Dominio | Sistema propietario | DataScope puede aportar | Skillmatch conserva |
|---|---|---|---|
| Personas y perfiles | Skillmatch | Ningún dato personal | Identidad, CV, experiencia, formación, evidencias |
| Competencias individuales | Skillmatch | Definición, catálogo, señales de demanda por skill | Nivel declarado/verificado, evidencias y brechas personales |
| Roles profesionales | DataScope, como taxonomía común versionada | IDs, nombres canónicos, alias, familias y relaciones de mercado | Selección del rol objetivo y contexto de la persona/vacante |
| Vacantes concretas | Skillmatch | Benchmarks y contexto agregado del rol/mercado | Publicación, ciclo de vida, requisitos, candidaturas y selección |
| Matching | Skillmatch | Taxonomía y benchmarks como contexto | Algoritmo, score, explicación, privacidad y decisión |
| Demanda laboral | DataScope | Tendencias agregadas de roles y skills | Uso de la señal en recomendaciones |
| Salarios | DataScope | Distribuciones y benchmarks con metodología | Presentación y comparación con expectativas individuales |
| Empresas | Mixto por dominios | Datos corporativos públicos/licenciados e indicadores laborales agregados | Cuenta, usuarios, vacantes, procesos y relación comercial |
| Valoraciones de empleadores | DataScope, si hay base legal y fuente legítima | Métricas agregadas y metodológicamente transparentes | Presentación al usuario y contexto de oportunidad |
| Carrera y aprendizaje | Skillmatch | Tendencias de mercado y mapa de roles/skills | Diagnóstico, itinerario individual, recursos y seguimiento |

## Entidades compartidas mediante identificadores

DataScope mantiene la taxonomía de mercado y publica IDs estables con versión:

- `role_id`
- `skill_id`
- `seniority_id`
- `industry_id`
- `location_id`
- `employer_id` (solo cuando la resolución de entidades sea fiable y lícita)

Skillmatch puede almacenar referencias a estos IDs, pero no debe crear taxonomías incompatibles en paralelo. Los atributos privados y las instancias individuales pertenecen a Skillmatch.

## Flujo de datos previsto

1. DataScope ingiere fuentes permitidas.
2. DataScope estandariza entidades y genera modelos analíticos.
3. DataScope publica únicamente datos autorizados, agregados cuando corresponda, con versión y metadatos.
4. Skillmatch consulta esos productos mediante API/contrato versionado.
5. Skillmatch combina el contexto de mercado con su información individual, sin enviar a DataScope perfiles privados innecesarios.

## No duplicación: ejemplos

- DataScope determina que `dbt` aparece en el 42% de las ofertas comparables de Analytics Engineer observadas en una muestra. Skillmatch determina si una persona domina dbt y qué brecha tiene.
- DataScope calcula una banda salarial de mercado con 95 observaciones válidas. Skillmatch compara esa referencia con la expectativa salarial de un candidato.
- DataScope publica atributos agregados de una empresa cuando la fuente lo permite. Skillmatch gestiona la vacante, la cuenta de empresa y la candidatura.

## Reglas del contrato

- No compartir tablas internas ni acceso SQL directo.
- No compartir PII ni datos privados de candidatos.
- Todo ID taxonómico tiene versión/fecha de vigencia.
- Todo endpoint tiene esquema, ejemplos, semántica y política de deprecación.
- El consumidor puede conocer `source_coverage`, `reference_period`, `data_type`, `sample_size`, `methodology_version` y `last_updated`.
