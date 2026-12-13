> **Decision actualizada (2026-12-13, ADR-0003):** Se mantiene la evolucion *in-place* en juandelaf1/DataScope. No se crea DataScope-Platform por ahora para preservar enlaces publicos (Pages/Kaggle/portfolio). La independencia se logra por identidad, arquitectura, gobernanza y calidad; no por mover repo ahora.

# Estrategia para independizar DataScope

## Situación comprobada

El repositorio `juandelaf1/DataScope` aparece en GitHub como `fork: true` y tiene como repositorio padre un proyecto académico anterior. Además, hay referencias heredadas en README (badges, enlaces y comandos de clonación) y metadatos de `pyproject.toml` que apuntan al repositorio anterior.

Limpiar esos textos no cambia el metadato de fork ni elimina la historia heredada de Git.

## Recomendación

Crear un repositorio nuevo e independiente para la evolución profesional de DataScope, con un árbol limpio y una historia de commits propia. Mantener el repositorio actual como archivo del ejercicio/prototipo original mientras se valida que todos los archivos migrados se pueden reutilizar.

No copiar ciegamente todo el árbol. Clasificar cada archivo en:

- `keep`: autoría propia y derechos claros.
- `adapt`: reutilizable con cambios y atribución/licencia preservadas.
- `exclude`: datos de terceros, salidas derivadas no redistribuibles, secretos, artefactos duplicados o materiales sin permiso claro.
- `review`: autoría, licencia o derecho de redistribución pendientes.

## Limpieza de identidad

En el nuevo repositorio:
- El nombre, descripción, README, badges, documentación, metadatos de paquete, Docker labels y enlaces deben referirse solo a DataScope.
- Eliminar referencias de branding y rutas de clonación del proyecto anterior.
- Sustituir `Pearsons_Four` en mensajes/logs/docstrings por `DataScope` donde sea solo branding heredado.
- Actualizar `pyproject.toml` (`name`, `description`, `project.urls.Repository`) y cualquier `docker-compose.yml`, workflow, notebook o guía que tenga URLs antiguas.
- No conservar informes, slides o notebooks del ejercicio si no aportan al producto actual o contienen conclusiones fuera del nuevo alcance.

## Atribución y licencias: lo que no debe borrarse

La independencia del producto no significa reescribir la autoría real. Si se reutiliza código del prototipo académico o de otros colaboradores:
- Conservar los avisos de copyright/licencia que correspondan.
- Mantener una sección breve y factual de agradecimientos/alcance histórico, separada del relato del producto actual.
- Describir con precisión qué fue trabajo colaborativo inicial y qué constituye la extensión individual.
- No reclamar como trabajo individual una parte creada por otras personas.
- No retirar una licencia o aviso MIT requerido para el código reutilizado.

También se debe revisar si los datos de terceros pueden trasladarse. La licencia del código no resuelve los derechos de LinkedIn, Glassdoor, Kaggle, Manfred ni otras fuentes.

## Secuencia de migración segura

1. Congelar el repositorio actual y registrar el commit de referencia.
2. Ejecutar auditoría de archivos y procedencia.
3. Seleccionar solo código y documentación útiles y autorizados.
4. Separar o retirar raw data y agregados cuyo derecho de redistribución no esté claro.
5. Crear repositorio nuevo desde cero (no usar GitHub Fork).
6. Añadir licencia y avisos de atribución adecuados.
7. Añadir estructura y documentación del nuevo producto.
8. Añadir el contenido migrado por lotes revisables.
9. Ejecutar instalación, pipeline, tests, dashboard y build de Docker.
10. Actualizar portfolio, enlaces externos, badge y documentación.

## Estado de ejecución

Esta es una estrategia/documentación; no se ha creado ni renombrado ningún repositorio remoto. La integración disponible rechazó la creación de una rama con 403, por lo que no se ha modificado la rama `main`.
