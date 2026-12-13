# DataScope — Product Charter

**Nombre:** DataScope  
**Descriptor:** Labour Market & Employer Intelligence  
**Tagline:** Reliable market data. Better career decisions.  
**Mercado inicial:** España.  
**Producto consumidor inicial:** Skillmatch.

## 1. Propósito

DataScope es una plataforma de inteligencia del mercado laboral. Convierte fuentes heterogéneas y autorizadas en datos comparables, documentados y consumibles sobre salarios, profesiones, competencias, demanda laboral y empleadores.

No es un portal de empleo, un ATS, un sistema de gestión de candidatos ni una aplicación de orientación individual. No compite con Skillmatch. Lo abastece con conocimiento agregado del mercado.

## 2. Usuarios y consumidores

- **Consumidor inicial:** Skillmatch, a través de contratos de datos/API.
- **Consumidor analítico:** analistas, investigadores y usuarios que necesiten consultar indicadores de mercado.
- **Consumidor potencial futuro:** otras aplicaciones, instituciones o equipos que necesiten benchmarks comparables.

## 3. Productos de datos

### Salary Intelligence
Benchmarks por rol, seniority, país/región/ciudad, sector, empresa cuando se pueda, periodo y moneda. Publicar mediana, percentiles, tamaño de muestra, tipo de observación y metodología. No calcular percentiles mezclando poblaciones incompatibles.

### Role Intelligence
Taxonomía versionada de familias profesionales, roles, especialidades, sinónimos, títulos observados y niveles. El ID canónico no debe depender del nombre mostrado.

### Skills Intelligence
Relaciones rol-skill y frecuencias de aparición en fuentes autorizadas. Distinguir skills requeridas, deseables y simplemente mencionadas solo cuando el origen permita inferirlo. No afirmar causalidad entre skills y salario a partir de correlaciones observacionales.

### Job Market Intelligence
Tendencias agregadas de vacantes y requisitos, con fechas, cobertura de fuentes, deduplicación y metodología. No administrar ofertas ni candidaturas individuales.

### Employer Intelligence
Información corporativa e indicadores laborales agregados. Mantener dimensiones independientes: compensación, beneficios, flexibilidad, satisfacción, cultura y desarrollo. Publicar valoraciones solo con fuentes y derechos adecuados, tamaños de muestra y fechas visibles.

### Data Trust & Coverage
Cobertura, antigüedad, completitud, distribución de fuentes, sesgos conocidos, calidad y linaje de cada producto.

## 4. No objetivos

- Portal de ofertas, alertas de empleo o gestión de candidaturas.
- Perfiles individuales o currículums.
- Motor de matching y ranking de candidatos.
- Verificación de habilidades de una persona.
- Planes individuales de aprendizaje o carrera.
- Copia de reseñas o puntuaciones de Glassdoor u otras plataformas.
- Expansión a numerosos países antes de consolidar método y calidad.

## 5. Propuesta de valor

1. **Comparabilidad:** entidades y medidas estandarizadas, con cohortes explícitas.
2. **Trazabilidad:** origen y transformaciones identificables.
3. **Transparencia:** cobertura, limitaciones, periodos y tipo de dato visibles.
4. **Interoperabilidad:** contratos versionados y API.
5. **Utilidad:** indicadores que ayudan a entender el mercado, no solo a mostrar datos.

## 6. Métricas de éxito del producto

- Porcentaje de registros con fuente, periodo y tipo de dato identificados.
- Porcentaje de salarios publicables que cumplen reglas de comparabilidad.
- Frescura por fuente y producto de datos.
- Cobertura por rol, seniority y geografía.
- Tasa de registros rechazados por controles de calidad.
- Número de contratos de datos versionados y tests de contrato.
- Tiempo de reproducción del pipeline desde un entorno limpio.
- Uso de endpoints por el consumidor de ejemplo/Skillmatch cuando exista integración real.

No utilizar número bruto de filas o países como principal prueba de calidad.
