# Dependencias del Pipeline

Este documento describe las dependencias entre los componentes del pipeline de datos, mostrando cómo los distintos módulos interactúan entre sí y con los datos a lo largo del proceso.  
El objetivo es garantizar la trazabilidad, modularidad y correcta orquestación de cada etapa del flujo.

---

## Justificación del Diagrama

Cada módulo cumple una función específica dentro del pipeline, pero depende del correcto funcionamiento de los anteriores.  
Esta relación jerárquica permite controlar los errores, mantener la consistencia y facilitar el monitoreo.  
El archivo de configuración (`pipeline_config.yaml`) actúa como punto de inicio, definiendo los parámetros para la orquestación completa.


Configuración (pipeline_config.yaml):
Define rutas, parámetros y dependencias de cada componente.
Sin este archivo, el orquestador no puede ejecutar el flujo correctamente.

Orquestador (orchestrator.py):
Es el componente central que coordina la ejecución secuencial de las etapas.
Depende del archivo de configuración y controla el orden de ejecución de los módulos.

Validación (data_validation.py):
Depende del archivo de configuración y del acceso a los datos en data/raw/.
Garantiza que los datos cumplan el esquema definido antes del procesamiento.

Procesamiento (data_processing.py):
Depende de que la validación haya sido exitosa.
Transforma, limpia y genera archivos procesados en data/processed/.

Enriquecimiento (data_enrichment.py):
Usa los resultados del procesamiento y los complementa con datos externos (catálogos o referencias).

Validación de calidad (quality_checks.py):
Evalúa los resultados enriquecidos antes de generar reportes finales.
Depende del éxito de todas las fases anteriores.

Reportes (data/outputs/):
Se generan tras superar las verificaciones de calidad.
Dependen de la ejecución completa del pipeline.