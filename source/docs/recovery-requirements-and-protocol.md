# AI Race Gazette · Requisitos y protocolo de cierre
**18 de diciembre de 2026 · Santiago de Chile · v1.0 del plan (no del producto)**

## Mandato y límites
Convertir Gazette en una publicación independiente en español que permita entender qué cambió en IA y tecnología, por qué importa y dónde verificarlo. Conservar artículos, URLs, hemeroteca y RSS del repositorio canónico. No incluye el funciones ajenas a la publicación, rediseño total, publicación automática sin control ni backfill masivo. El responsable del producto y aprueba publicación, reactivación y gastos. La coordinación de Gazette lleva el registro, opera la preparación editorial y verifica cada entrega. Antes de producción, la revisión de evidencia debe ser independiente de la implementación cuando sea posible; en su defecto, una segunda pasada explícita con checklist y pruebas reproducibles.

## Requisitos y pruebas de aceptación
| ID | Requisito | Evidencia para cerrar |
|---|---|---|
| GZ-01 | Preservar archivo y corregir la trazabilidad | Comparar JSON, RSS y páginas con la base; registrar fechas faltantes y conteos antiguos. No etiquetar cobertura completa sin evidencia que cumpla el estándar. |
| GZ-02 | Editar por relevancia y evidencia | Una portada nueva en copia privada, con principal ilustrada y breves genuinos. Cada ficha guarda fuente original, fecha del hecho y de verificación, y distingue afirmaciones del proveedor de resultados independientes. Si falta evidencia, se retiene. |
| GZ-03 | Leer con comodidad y acceder a las fuentes | Móvil en una columna sin desplazamiento horizontal, jerarquía clara, navegación por teclado y contraste; A4 sin cortes. Hemeroteca, enlaces permanentes y RSS siguen accesibles. |
| GZ-04 | Publicar y corregir sin dañar el archivo | Ensayo con una noticia nueva, una corrección con el mismo identificador y una vuelta a la versión anterior. Las salidas se mantienen alineadas; una repetición no duplica ni altera fechas; si no hay novedad, no escribe. |
| GZ-05 | Operar y demostrar frescura | Distinguir última noticia, última ejecución exitosa y estado de cobertura. Probar autorización antes de reactivar la tarea original. Tras aprobación, verificar una edición real y una corrida posterior, sin intervención de emergencia. |

## Protocolo operativo
1. **Entrada:** revisar el historial de cambios y el trabajo paralelo. Abrir un solo lote con objetivo, responsable, evidencia esperada y riesgo. Apuntar a la rama y versión de partida.
2. **Edición:** priorizar impacto real, no volumen. Para datos sensibles o discutidos, contrastar con una fuente independiente cuando esté disponible y explicitar incertidumbre. Hacer correcciones trazables; misma noticia, mismo identificador. Arte con procedencia y texto alternativo, sin presentarlo como fotografía documental.
3. **Control:** preparar en copia aislada. Guardar diferencia, pruebas, revisión y versión recuperable. No considerar una prueba técnica verde como prueba de frescura, investigación completa o precisión factual.
4. **Salida:** presentar al responsable del producto paquete de aprobación con cambios, pruebas, punto de restauración y pendientes. Tras aprobación, una sola persona/proceso publica; verificar portada, noticia, RSS, espejo, buscador y última ejecución. Si divergen, detener publicación, conservar evidencia y recuperar la última versión sana según el procedimiento aprobado.
5. **Seguimiento:** registrar en Activity las decisiones, resultados y el próximo paso. No interrumpir por cada cambio. Si falta una decisión, pedir solo esa; si no se puede publicar, el estado es «lista para revisión», no «terminada».

## Orden y primera acción ya ejecutada
- **P0 · Trazabilidad:** levantamiento hecho y discrepancias clasificadas abajo. La próxima intervención prepara reconciliación en copia, con pruebas que distingan «publicado» de «investigación cerrada».
- **P1 · Edición piloto:** preparar edición actual con fuentes, portada, lectura móvil y A4. No esperar a ilustrar todos los artículos antiguos.
- **P2 · Operación:** probar novedades, correcciones, repetición, ausencia de novedades y reversión. Recuperar conexión de Newsroom sin pedir credenciales por chat.
- **P3 · Cierre:** aprobación de salida, comprobar producción y primer ciclo editorial. Avisar al responsable del producto.

### Evidencia base y reconciliación inicial
Versión auditada: [cd08fa7](https://github.com/cookiecodespy/ai-race-gazette/tree/cd08fa7f06c9502888d62a05c37c2eed0de2cdb8). 270 artículos; última fecha 19/10; 58 pruebas más navegador en producción; ensayo de corrección y guardas de duplicación; Newsroom pausada. El número de notas publicadas no implica que cada fecha se haya investigado exhaustivamente.

| Fecha | Registro de investigación | Archivo publicado | Acción |
|---|---:|---:|---|
| 2026-10-08 | 27 | 29 | Contrastar evidencia; conservar pendiente |
| 2026-10-09 | 15 | 20 | Contrastar evidencia; conservar pendiente |
| 2026-10-10 | 1 | 3 | Contrastar evidencia; conservar pendiente |
| 2026-10-11 | 0 | 4 | Contrastar evidencia; conservar pendiente |
| 2026-10-12 | Sin fila | 14 | Añadir inventario sin afirmar auditoría |
| 2026-10-13 | Sin fila | 23 | Añadir inventario sin afirmar auditoría |
| 2026-10-14 | Sin fila | 18 | Añadir inventario sin afirmar auditoría |
| 2026-10-15 | Sin fila | 21 | Añadir inventario sin afirmar auditoría |
| 2026-10-16 | Sin fila | 16 | Añadir inventario sin afirmar auditoría |
| 2026-10-17 | Sin fila | 3 | Añadir inventario sin afirmar auditoría |
| 2026-10-18 | Sin fila | 5 | Añadir inventario sin afirmar auditoría |
| 2026-10-19 | Sin fila | 5 | Añadir inventario sin afirmar auditoría |

No se editaron el registro canónico, la web ni la automatización de publicación.

### Reproducir el diagnóstico
Desde `source/`, ejecute `python3 scripts/coverage_reconciliation.py`. El informe es de solo lectura: una fecha con cero publicaciones no equivale a una fecha sin fila de investigación. La comparación no acredita una auditoría, no modifica datos y no sustituye a `scripts/validate_research_ledger.py`. Mientras haya divergencias, no se da por cerrada la cobertura.
