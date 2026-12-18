# Gazette · Misión reconstruida y definición del diario
**18 de diciembre de 2026 · Decisión de producto, sin cambios en producción**

## Lo original y lo nuevo
- **Propósito original comprobado:** un periódico web en español sobre novedades de IA y tecnología, con profundidad editorial, arte de grabado, hemeroteca y enlaces a fuentes primarias. El [primer brief](https://github.com/cookiecodespy/ai-race-gazette/commit/eb78b97) y [la publicación original](https://github.com/cookiecodespy/ai-race-gazette/commit/c803d21) están en la [rama de historia conservada](https://github.com/cookiecodespy/ai-race-gazette/tree/archive/original-gazette-history). Nació en el portafolio; se separó preservando la URL pública. La [auditoría de migración](../../docs/cutover-report-2026-10-10.md) registra 253 commits históricos preservados al corte, no 253 artículos.
- **Misión del relanzamiento:** seleccionar y explicar las novedades que cambian algo, en vez de replicar un feed. Cada reportaje nuevo requiere evidencia editorial y una ilustración propia que ayude a entender su tema. La web pública demuestra investigación, diseño y operación reproducible; el producto no se mide por cuántas notas se publiquen.
- **Meta nueva, después del relanzamiento:** aprovechar la misma selección en una edición matinal privada con dos hojas A4 impresas por ambos lados. La personalización y el envío a impresora son otra fase; no se agregan datos personales al repositorio, al feed ni a las páginas públicas.

## Evidencia cruzada
| Fuente | Qué aporta | Límite |
|---|---|---|
| GitHub · repositorio independiente | Historia migrada, aplicación, archivo de 270 artículos, RSS, filtros, comandos y validadores. La web vigente coincide con el archivo verificado. | Última noticia 19/10; Newsroom pausada; 12 discrepancias del registro; solo un arte específico publicado. |
| Copia de trabajo Omarchy | Hace trazable la migración desde el portafolio y conserva evidencia de integridad, configuración de Pages, compilación y despliegue del corte. | Evidencia histórica, no sustituye las verificaciones actuales. |
| Respaldo Kingston | Brief original, captura de diseño, cuatro ilustraciones más dos texturas de papel PNG y capturas de iteraciones móvil/escritorio. La referencia principal coincide byte a byte con `assets/reference-look.jpg` del repositorio. | Arte histórico de referencia, no catálogo de imágenes propias para noticias nuevas. |
| Partición Ubuntu montada | Verificación de sistema y búsqueda por nombre en carpetas accesibles de trabajo/descargas. | No apareció otra copia de Gazette en las rutas inspeccionadas. No se arrancó Ubuntu ni se revisaron perfiles privados de apps. |
| Video de referencia, observado | Impreso con cabecera fechada, jerarquía editorial clara y selección matinal; las secciones personales conviven en el papel. | No copiar identidad gráfica ajena ni mezclar información personal con la publicación pública. |

## Decisión de producto
**Un flujo editorial, dos productos de lectura.** La web y la versión de impresión comparten las historias verificadas, sus fuentes, arte e identificadores. La portada es una edición curada, no solo una cuadrícula de notas. La hemeroteca queda accesible aparte. X y otras redes pueden sugerir qué investigar; una publicación viral no sustituye una fuente. Mantener los hallazgos con fecha, impacto, límites y enlace original.

Tener un PDF es una prueba de maquetación, no de automatización. La muestra histórica A4 validó composición de una página y lectura móvil; no fue una edición nueva ni un ensayo de impresión automática.

## Secuencia y próximos criterios verificables
1. **Piloto nuevo:** tres noticias de actualidad distintas, cada una con evidencia primaria y arte específico, nunca una imagen de reserva. Usar como lengua visual el grabado detallado de la referencia recuperada, con texto limpio e imágenes diferenciadas. Incluir en el piloto una nota anterior revisada con el mismo estándar para comprobar continuidad. Actualizar las 270 por lotes sin bloquear la actualidad ni sustituir la hemeroteca.
2. **Experiencia pública:** portada con fecha y jerarquía, artículos enlazados, fuentes visibles, controles accesibles y versión A4 imprimible sin cortes. Probar portada y notas en anchos móvil/escritorio, conservar rutas antiguas y validar RSS. Preparar transición reversible y pedir aprobación antes de publicar o reactivar Newsroom.
3. **Edición privada posterior:** cuatro caras A4: portada con hallazgo principal y lectura rápida; contexto/noticias secundarias; agenda y pendientes verificados; dos misiones sugeridas y espacio de notas. Dividir si el contenido no cabe con legibilidad; no rellenar. Ninguna salida privada entra a GitHub.
4. **Entrega física posterior:** confirmar impresora con doble cara automático, autorización y sistema disponible a la hora acordada. Ensayar cuatro caras en dos hojas y una sola copia por edición; verificar sin red, sin papel, reintento y cancelación, y dejar el PDF privado disponible como alternativa. No confundir dúplex manual ni cola aceptada con papel impreso.

Relacionados: [protocolo de cierre](recovery-requirements-and-protocol.md), [estándar de relanzamiento](relaunch-editorial-and-visual.md) e [inventario histórico](../research/archive-review/README.md).
