# DataScope — data governance, provenance & publication policy

## 1. Tipos de información

Cada fila/medida debe tener un tipo de evidencia inequívoco:

| `observation_type` | Definición | Uso permitido en benchmarks |
|---|---|---|
| `observed` | Observación individual publicada/recogida con derechos para ese uso | Sí, tras validación y agregación apropiada |
| `published_range` | Banda o intervalo publicado por una fuente | Sí, como banda publicada; no simular observaciones individuales |
| `official_statistic` | Estadística oficial de una unidad estadística definida | Sí, respetando unidad y metodología |
| `derived` | Métrica calculada a partir de entradas identificables | Sí, documentando fórmula y fuentes |
| `synthetic` | Registro artificial creado por muestreo o generación | Solo pruebas/demo aislada y con etiqueta visible |
| `unknown` | No puede acreditarse el origen o naturaleza | No publicar como benchmark |

## 2. Metadatos de procedencia mínimos

Cada dataset/tabla publicable debe poder responder:

- Qué fuente originó los datos (`source_id`).
- Qué licencia y condiciones aplican (`license_status`, `redistribution_status`).
- Cuándo se extrajeron (`collected_at`) y a qué periodo se refieren (`reference_period`).
- Qué transformaciones se aplicaron (`transformation_version`, `methodology_version`).
- Qué tipo de evidencia representan (`observation_type`).
- Qué cobertura y limitaciones tienen.
- Si los datos se pueden redistribuir y bajo qué condiciones.

## 3. Reglas salariales

- No juntar `synthetic` con `observed` ni con `published_range` para calcular una mediana observada.
- Una banda publicada debe conservar `salary_min` y `salary_max`; no generar pseudorregistros para simular una distribución.
- Mantener moneda original, periodo (anual/mensual/hora), salario bruto/neto cuando se conozca y país de referencia.
- Mantener por separado el valor nominal y los ajustes de poder adquisitivo.
- No denominar PPP a un proxy de PIB per cápita.
- No convertir moneda con un factor constante sin declarar el tipo de cambio, fecha y fuente.
- Segmentar por rol, seniority, ubicación, periodo y población de origen antes de comparar.
- Definir supresión o advertencia para grupos con tamaño insuficiente.

## 4. Fuentes y licencias

El estado inicial de cada fuente debe ser `review_required` salvo que exista evidencia documental de permisos y licencia adecuados.

No asumir que:
- Un CSV descargado es redistribuible.
- Un dato visible en una página puede ser raspado o redistribuido.
- La licencia MIT del código concede derechos sobre datasets de terceros.
- Un agregado derivado está automáticamente libre de restricciones.

Mantener atribución, términos y avisos. Nunca incluir cookies, credenciales, datos personales o dumps restringidos en el repo.

## 5. Confianza y calidad

En primera versión, publicar dimensiones observables por separado:
- `sample_size`
- `source_count`
- `source_diversity`
- `freshness_days`
- `coverage_rate`
- `dispersion_metric`
- `observation_type_mix`
- `methodology_version`

No condensarlas inmediatamente en una única cifra opaca. Un `DataScope Confidence Score` solo se incorporará cuando sus componentes, pesos, umbrales, sensibilidad y limitaciones estén documentados y probados. No es una probabilidad ni un intervalo de confianza estadístico salvo calibración demostrada.

## 6. Reglas de publicación

1. No publicar datos personales.
2. No publicar observaciones individuales de fuentes con restricciones de redistribución.
3. No publicar un benchmark sin periodo, moneda, granularidad y tipo de evidencia.
4. No mostrar un ranking de empresas/roles si el tamaño de muestra o metodología no lo soportan.
5. Mostrar las limitaciones junto a la visualización, no escondidas en una nota legal.
6. Los datos sintéticos deben usar una fuente/namespace separado y un rótulo persistente.
