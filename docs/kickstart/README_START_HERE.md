# DataScope — paquete de arranque

Este paquete establece la dirección del producto y el primer plan de trabajo. No es una afirmación de que el repositorio remoto ya haya sido modificado.

## Orden de lectura

1. `PROMPT_MAESTRO_DATASCOPE.md` — instrucciones rectoras para el agente de desarrollo.
2. `docs/00_PRODUCT_CHARTER.md` — producto, clientes, problema y alcance.
3. `docs/01_SKILLMATCH_BOUNDARIES.md` — separación de responsabilidades y datos compartidos.
4. `docs/02_DATA_ARCHITECTURE.md` — arquitectura objetivo y capas.
5. `docs/03_DATA_GOVERNANCE.md` — gobierno, clasificación, procedencia y reglas de publicación.
6. `docs/04_PORTFOLIO_EVIDENCE.md` — cómo presentar el proyecto y qué habilidades demuestra.
7. `docs/05_REPOSITORY_INDEPENDENCE.md` — estrategia para dejar atrás el estado de fork sin falsear la procedencia.
8. `docs/06_DELIVERY_PLAYBOOK.md` — formato que debe seguir cada entrega.
9. `docs/ROADMAP.md` — fases de desarrollo.
10. `data/source_registry_template.csv` y `contracts/salary-benchmark.example.json` — plantillas de datos.

## Estado de aplicación

El repositorio remoto `juandelaf1/DataScope` fue inspeccionado. Se confirmó que GitHub lo marca como fork del repositorio académico anterior y que hay referencias heredadas en README y metadatos. También se confirmó que hay un directorio `dbt/` con un modelo aislado que requiere auditoría.

Se intentó crear una rama de trabajo a través de la integración de GitHub, pero la operación fue rechazada por permisos (`403 Resource not accessible by integration`). Por ello, **este paquete aún no está incorporado ni comprometido en GitHub**. Debe aplicarse en una rama local o en el nuevo repositorio cuando esté creado.

## Regla principal

No se debe eliminar atribución o licencia necesaria. La marca y documentación activa deben ser DataScope, pero la limpieza del branding no puede convertir trabajo académico colaborativo en una afirmación falsa de autoría individual.
