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

## Estado de aplicacion (actualizado 2026-12-13)

El paquete **si fue incorporado** en juandelaf1/DataScope (docs/kickstart/, docs/market-expansion-plan.md, data/source_registry.csv).

**Decision estrategica actual:** continuar en el repo existente juandelaf1/DataScope (in-place evolution). No crear DataScope-Platform ni migrar a otro repo por ahora, para no romper enlaces publicos (GitHub Pages, Kaggle, portfolio). Ver docs/decisions/ADR-0003-in-place-product-evolution.md y docs/audits/SPRINT_0_REPOSITORY_AUDIT.md.

## Regla principal

No se debe eliminar atribución o licencia necesaria. La marca y documentación activa deben ser DataScope, pero la limpieza del branding no puede convertir trabajo académico colaborativo en una afirmación falsa de autoría individual.
