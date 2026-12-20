# Revisión · MiniMax M3.1 Flash: lanzamiento, tarifa y pesos

**20 de diciembre de 2026 · Archivo del 19 de octubre · Dictamen: corregir.** Candidato editorial; arte pendiente. No cambia el artículo publicado.

- ID: `minimax-m3-1-flash-launch-2026-10-19`
- Evento: `minimax-m3-1-flash-official-launch-015-060-0015-api-2026-10-19`
- [URL de archivo](https://cookiecodespy.github.io/ai-race-gazette/noticias/2026-10-19/minimax-m3-1-flash-launch-2026-10-19/). Mantener fecha, ID, ruta y GUID.
- Base verificada: `72f4577ba082cdb299f76656886b33bec15dc663`, nota versión 2.

| Afirmación | Evidencia y decisión |
| --- | --- |
| El modelo debutó el 19/10 por API, M Plan y MiniMax Code. | [Anuncio de MiniMax](https://www.minimax.io/blog/minimax-m31f), fechado el 19/10. Conservar, separándolo de la disponibilidad de pesos. [Vercel AI Gateway](https://vercel.com/ai-gateway/models/minimax/minimax-m3.1-flash) también lista el modelo; esto no verifica disponibilidad regional ni las condiciones de los planes de MiniMax. |
| US$0,15 entrada, US$0,60 salida y US$0,015 caché por millón de tokens. | El anuncio y la [tarifa oficial consultada el 20/12](https://platform.minimax.io/docs/pricing/overview#llm) coinciden. Precisar que la tarifa menor corresponde a lectura de entrada reutilizada, no a toda entrada ni a una cuota de M Plan. |
| Casi tres veces más rápido y un 70 % menos de coste. | El anuncio atribuye ambas mejoras al proveedor; la reducción de coste se refiere al uso en tareas de agentes, frente al predecesor según MiniMax. No extrapolar a cada tarea, proveedor o región. Quitar del titular la multiplicación de velocidad y no presentar los números como prueba propia. |
| Los resultados publicados muestran desempeño en software y uso de herramientas. | La [ficha oficial del modelo](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) documenta distintos entornos de evaluación; por ejemplo, DeepSWE v1.1 usa mini-SWE-agent y contexto de 512K. Es información del fabricante, no reproducción por Gazette. Quitar la lista de cifras del cuerpo corto y no convertir un benchmark en garantía de éxito. |
| Los pesos todavía no están disponibles. | Era el estado que describía el anuncio de octubre. Al 20/12, el [repositorio oficial de MiniMax](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/tree/main) ofrece archivos de pesos y una [licencia propia](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/blob/main/LICENSE). Añadir una actualización fechada, sin afirmar la fecha exacta de la liberación, ni que sea una licencia abierta sin condiciones. No se descargó, ejecutó ni probó el modelo. |
| Space Bunny y su volumen histórico. | MiniMax vincula ese alias a una versión previa en el anuncio; la cifra de uso es declarada por la empresa y no es necesaria para explicar la noticia. Quitarla del candidato. |

## Candidato de texto

**Titular.** MiniMax lanza M3.1 Flash con una API de bajo coste para agentes.

**Bajada.** El modelo debutó el 19 de octubre con tarifas separadas para entrada, salida y lectura de caché. La empresa anunció mejoras de velocidad, pero el ahorro de un flujo completo también depende de los reintentos.

**Qué cambia.** M3.1 Flash llegó primero a los servicios de MiniMax. La tarifa de la API fue de US$0,15 por millón de tokens de entrada, US$0,60 de salida y US$0,015 de entrada leída desde caché. Para comparar opciones en una tarea de varios pasos, conviene medir cuánto cuesta terminarla bien, no solo cuánto cuesta cada llamada. MiniMax reportó sus propias mejoras; Gazette no midió latencia ni coste de tareas.

**Actualización, 20/12.** En octubre los pesos quedaron anunciados para más adelante. Al revisar la nota, ya figuran en el repositorio de MiniMax con su propia licencia. Tener acceso a los archivos no significa que puedan ejecutarse en cualquier equipo ni que el uso esté libre de condiciones.

## Arte y aceptación

- Propuesta: un grabado apaisado de una prensa que reutiliza una matriz tipográfica para componer varias pruebas de una misma página. Enmarcar la matriz y sus copias, no un servidor genérico. Tinta fina, fondo marfil limpio, sin texto, logotipos, roturas ni manchas.
- Alt provisional: «Grabado de una prensa y una matriz reutilizada para imprimir varias pruebas».
- El recurso anterior es genérico. No se copió arte de las fuentes. Pendiente crear el original, comprobar legibilidad a tamaño pequeño y en A4, y verificar recorte/crédito antes de integrar.
- Sigue en el lote del 19/10. La nota de NorForge permanece pendiente de una revisión acotada a contexto, cifras atribuibles y respuesta defensiva, sin reproducir detalles operativos.
