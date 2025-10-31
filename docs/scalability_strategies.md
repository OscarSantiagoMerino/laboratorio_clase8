# Estrategias de Escalabilidad

Este documento describe las estrategias de escalabilidad del pipeline de datos, organizadas en tres niveles de complejidad y volumen de procesamiento.  
Cada nivel utiliza diferentes herramientas y enfoques para mantener la eficiencia, confiabilidad y optimización de costos del sistema.

---

## Nivel 1: Procesamiento Local
- **Volumen de datos:** < 1 GB  
- **Herramientas:** Pandas, Python puro  
- **Ejecución:** GitHub Actions estándar  
- **Ventajas:**
  - Ideal para desarrollos iniciales y pruebas locales.
  - Configuración simple y bajo costo.
  - Fácil de depurar y mantener.

---

## Nivel 2: Procesamiento en la Nube (Azure)
- **Volumen de datos:** 1 GB – 10 GB  
- **Herramientas:** Azure Functions, Azure Batch  
- **Ejecución:** Orquestación automatizada en la nube.  
- **Ventajas:**
  - Escalado automático de recursos.
  - Pago por uso.
  - Alta disponibilidad y facilidad de integración con otros servicios.

---

## Nivel 3: Procesamiento Distribuido
- **Volumen de datos:** > 10 GB  
- **Herramientas:** Azure Databricks, Azure Synapse  
- **Ejecución:** Clústeres distribuidos para procesamiento paralelo.  
- **Ventajas:**
  - Optimizado para grandes volúmenes de datos (Big Data).
  - Permite paralelizar operaciones complejas.
  - Integración nativa con data lakes y entornos de análisis avanzados.
