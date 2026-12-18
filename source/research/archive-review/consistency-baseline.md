# Consistencia editorial · Primera medición
**18/12/2026 · 270 artículos.** Se compararon cohortes por fecha del hecho; esto no reconstruye la secuencia exacta de edición de cada nota.

| Señal | Septiembre (86) | Octubre (184) |
|---|---:|---:|
| Solo una URL de fuente distinta | 61 (71 %) | 45 (24 %) |
| Imagen de portada genérica `hero.webp` | 49 (57 %) | 101 (55 %) |
| Ilustración propia registrada | 0 | 1 |
| Sin secciones estructuradas | 0 | 5 |
| Mediana de palabras de la bajada | 37 | 39 |

Método: leer `data/news.json`, agrupar por `date`, contar URLs únicas en `source` + `relatedSources` y presencia de `sections`; arte propio según `imageStatus`. URL única no implica información incorrecta, y dos URLs no implican independencia. Los 270 comparten número de versión, pero no el mismo nivel de evidencia ni la misma presentación.

**Criterio para la primera tanda:** conservar identidad y hechos; encabezado, bajada, contexto, límites y atribución con un patrón común; buscar corroboración donde cambie la confianza y no agregar fuentes por cuota; arte único con crédito. Empezar comparando el control TorchNeuron con una historia nueva; aplicar a los demás lotes solo después de probar que el formato funciona en móvil e impresión. No numerar en bloque como «auditado» ni forzar tablas de precios o extensiones que no correspondan.
