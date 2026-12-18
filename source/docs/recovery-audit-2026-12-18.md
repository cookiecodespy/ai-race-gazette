# AI Race Gazette — auditoría de recuperación (18 diciembre 2026)

> Corte de lectura: 2026-12-18, America/Santiago. No sustituye los registros vivos. Releer `main`, la tarea ChatGPT y los workflows antes de actuar. No declarar listo el lanzamiento por el solo hecho de que Pages cargue.

## Dictamen

**La web está operativa, pero el proyecto NO está completo ni actualizado.** Es necesario recuperar Newsroom, distinguir el diseño de referencia y cerrar la deuda visual y editorial. Las verificaciones del sitio siguen pasando, pero NO comprueban frescura informativa.

### Evidencia comprobada

- `main` encontrado en `d998a51c29d8126b42c43961c9acad6bcff952ad`, último commit de publicación: **2026-10-20 05:24:20 UTC**, `build: publish AI Race Gazette frontend and indexable articles`.
- `data/news.json` y `source/public/data/news.json` idénticos según SHA Git: `9cd67f7a7c6c085ec0c2095dc0be2ba674d8690e`. RSS público y espejo idénticos: `04b1471cbb656319ffbc84957f1a394aaf57a080`.
- 270 artículos, todos `articleVersion: 2`, en 49 fechas desde 2026-09-01 hasta **2026-10-19**; 107 compañías o actores.
- `dailyCoverage` y `source/docs/history-coverage.json`: 47 `partial`, 2 `pending` (2026-09-26 y 2026-10-03), **0 `complete`**. La evidencia de investigación `source/research/coverage-audit.json` termina en 2026-10-11: no equivale a auditoría cerrada de todas las fechas.
- Backlog `source/ops/backlog.json`: 83 tareas: 52 `done`, 8 `in_progress`, 19 `queued`, 2 `blocked`, 2 `cancelled`. Dejar claro que esta cola no ha sido actualizada sistemáticamente desde octubre y requiere reconciliación factual antes de marcar nuevas tareas hechas.
- `visual/image-queue.json`: 270 artículos en cola; **1 `complete`**, 228 `brief-ready`, 41 `needs-art-direction`, 28 prioridades P0 pendientes. `asset-manifest.json` tiene cinco imágenes, cuatro de biblioteca y una específica.
- Distribución de portadas: `assets/hero.webp` en **150/270**, `globe.webp` en 81, `google.webp` en 33, `mistral.webp` en 5, ilustración específica en 1. Reutilización dominante = (150 - 1)/270 = **55,2 %** frente a la meta de <=30 %.
- Prueba pública automatizada del 2026-12-17 completó `success`: [GitHub Actions](https://github.com/cookiecodespy/ai-race-gazette/actions/runs/50126719115). La prueba verifica rutas, espejos, RSS, SEO, imágenes cargables y navegador móvil, pero NO la frescura de artículos.
- La automatización ChatGPT `AI Race Gazette Newsroom` (`6ac671bed2e8819184ed6fce0a20e531`) está **paused / is_enabled=false**. Última ejecución: **2026-10-24 15:22:32 UTC**. Resultado registrado: la conexión GitHub exigió autorización antes de leer el primer documento, por lo que hubo 0 commits y detención. No reactivarla a ciegas ni crear una copia duplicada.

## Fases de recuperación y criterios de aceptación

### R0 — Recuperar operación sin riesgos (bloqueante)

1. Resolver permisos/autorización de GitHub dentro del contexto de la tarea existente, sin exponer tokens. Confirmar lectura de los documentos canónicos en una ejecución controlada.
2. Hacer un ejercicio de una sola ronda con escritura simulada o prueba reversible; verificar `id`/`eventKey`, espejos, RSS, tests y manejo de concurrencia. **No iniciar backfill de casi dos meses desde la tarea horaria**.
3. Reactivar la tarea original solo tras evidencia de conexión y con autorización expresa del propietario. No crear otra Newsroom en paralelo.
4. Mostrar en el sitio y/o dashboard interno `Última noticia`, `Última ejecución confirmada`, estado de sincronización y antigüedad. **No confundir smoke PASS con noticias actualizadas**.

### R1 — Recuperar contenido editorial

1. Registrar explícitamente 2026-10-20 a 2026-12-18 como intervalo sin cobertura verificada, no como días completos ni con noticias inventadas.
2. Separar reinicio prospectivo de actualidad (desde la fecha de recuperación) del backfill histórico investigado por bloques semanales.
3. Investigar con fuentes oficiales y corroboración, etiquetar fecha del acontecimiento vs fecha de verificación, desduplicar y actualizar atómicamente cinco archivos editoriales canónicos. No volver a usar títulos ficticios ni extender artificialmente contenido para pasar palabras.
4. Finalizar la segunda pasada Research Backbone sobre fechas anteriores, cerrar únicamente días con evidencia. Reconciliar `coverage-audit`, historial y backlog.

### R2 — Producción visual

1. Si se confirma el requisito de una ilustración propia por reportaje, habilitar un Visual Desk separado del Newsroom horario.
2. Prototipo seguro: seleccionar 3 noticias P0, aprobar prompts, generar imágenes a través de proveedor con API y presupuesto explícito, QA factual y visual, WebP, crédito y `alt`, publicar de forma atómica binario + manifest + queue + espejos, CI y Pages.
3. Priorizar llegar a <=30 % de reutilización dominante, vaciar los 28 P0; no prometer arte para todas las noticias sin medir costo y latencia.
4. GPT Image mediante OpenAI API exige acceso/credenciales y facturación separada de la suscripción ChatGPT. No suponer que una tarea ChatGPT puede crear, descargar y subir binarios sin comprobar herramientas. Ver [documentación oficial](https://developers.openai.com/api/docs/guides/image-generation).

### R3 — Experiencia, referencia e inicio de la v1.0

- Referencia propuesta por el propietario: `https://www.instagram.com/reel/DeC7ADnRBtA/`. **No fue posible ver el video desde el acceso disponible el 18 de diciembre**. No afirmar fidelidad visual sin obtener video/capturas; confirmar si se pretende reproducir sitio, motion, scroll, layout, typografía o generación de contenido.
- Capturar screenshots comparables de portada, tarjeta, reportaje y móvil; acordar el diseño objetivo y una checklist visual (componentes, interacciones, accesibilidad, rendimiento).
- Volver a correr `release_readiness.py --strict`, QA factual de muestra, QA móvil/SEO/OG, rollback y revisión de autonomía.
- Definir `v1.0` como alcance verificable; mover ideas no esenciales a `v1.1` sin marcar tareas incompletas como hechas.

## Qué no hacer

- No borrar o reiniciar el archivo de 270 artículos ni reescribir IDs.
- No tocar el repositorio del portafolio `cookiecodespy/cookiecodespy.github.io`.
- No confundir `github pages PASS` o `image-queue synced` con actualidad o imágenes nuevas.
- No unir imagen y texto en una ejecución monolítica que impida publicar noticias cuando falle la generación visual.
- No reactivar una automatización pausada sin resolver su motivo de autorización y sin probar su control de concurrencia.

## Primer siguiente paso

**Bloque R0, autenticación de la tarea y prueba de recuperación controlada.** En paralelo, obtener el video o 2-3 capturas del Reel de referencia para concretar diseño; después desarrollar R2/R3 según la experiencia real que se quiere reproducir.

## Continuidad de recuperación
Los [requisitos y el protocolo de cierre](recovery-requirements-and-protocol.md)
registran el siguiente lote y su prueba de aceptación. El diagnóstico de
conciliación es de solo lectura; no actualiza los registros por cuenta propia.
