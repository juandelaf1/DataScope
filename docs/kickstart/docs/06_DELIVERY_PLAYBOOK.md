# Playbook de entregas — DataScope

Cada interacción de desarrollo debe ser una unidad de trabajo completa y comprobable.

## Formato de una entrega

### 1. Objetivo
Qué se construye, qué problema resuelve y qué consumidor lo necesita.

### 2. Diagnóstico
Archivos inspeccionados, situación real y dependencias. No asumir estados no verificados.

### 3. Decisiones
Alternativas consideradas, elección y trade-offs. Crear una ADR si la decisión afecta arquitectura, modelado, fuente, licencia, API o privacidad.

### 4. Plan de cambios
Lista de rutas exactas, nuevos archivos, archivos modificados y motivo.

### 5. Implementación
Cambios pequeños, tipados, legibles, parametrizados y con manejo de errores. No duplicar funciones existentes.

### 6. Validación
- Comandos exactos ejecutados.
- Tests añadidos/actualizados.
- Resultado real (pasaron/fallaron/no ejecutados).
- Validación de datos y ejemplos.

### 7. Documentación y portfolio
- README/diccionario/diagrama/ADR actualizados.
- Capturas o visualización reproducible cuando aplique.
- Habilidades que demuestra el entregable.

### 8. Cierre
- Cambios realizados.
- Evidencia.
- Riesgos y limitaciones pendientes.
- Cómo reproducir.
- Siguiente paso único y recomendado.

## Definición de Done

Una tarea no está terminada solo porque el código se haya escrito. Debe cumplir:
- Aceptación funcional.
- Tests automatizados relevantes.
- Calidad de datos y seguridad aplicables.
- Documentación suficiente para reproducir.
- Contratos/compatibilidad si afecta a consumidores.
- Evidencia de ejecución o limitación declarada.
- No introducir deuda ni duplicación injustificada.

## Convención de commits

Usar Conventional Commits, por ejemplo:
- `docs: define DataScope product boundaries`
- `feat: add salary benchmark staging model`
- `test: add salary provenance quality checks`
- `fix: separate synthetic salary samples from observed data`

## Regla de colaboración con el usuario

Explica cada paso en español claro. Da instrucciones ejecutables, con rutas, comandos y resultados esperados. No pidas que repita información ya disponible. Cuando existan varias alternativas, recomienda una y explica brevemente el criterio.
