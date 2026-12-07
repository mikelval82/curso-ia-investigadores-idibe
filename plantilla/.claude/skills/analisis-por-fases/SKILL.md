---
name: analisis-por-fases
description: Guía un análisis de datos por fases (plan, exploración, preprocesamiento, análisis, figuras y revisión) en una carpeta propia dentro de analisis/. Úsala cuando el investigador pida analizar datos, poner a prueba una hipótesis, derivar un análisis de otro o retomar uno a medias.
---

# Análisis por fases

Cada análisis vive en su carpeta, `analisis/ANN_Hx_nombre-corto/` (por ejemplo, `A03_H1.1_umbral-90`), y deja rastro de todo lo que se hizo. El investigador decide; tú propones, ejecutas y anotas.

Al terminar cada fase, apunta en `PIZARRA.md` qué se hizo y para antes de pasar a la siguiente. No encadenes fases sin el visto bueno del investigador.

## Fase 0 · Dónde va y qué se va a hacer

1. Lee `analisis/INDICE.md` y `contexto/HIPOTESIS.md`.
2. Pregunta qué es este análisis y recomienda una opción:
   - **Continuación** de un análisis abierto: se trabaja en su carpeta.
   - **Derivación** de un análisis cerrado: carpeta nueva que apunta a él.
   - **Hipótesis nueva**: carpeta nueva sin origen.
3. En una carpeta nueva:
   - El número es el siguiente libre en `INDICE.md`.
   - Copia `.claude/skills/analisis-por-fases/plantillas/PIZARRA.md` e `INFORME.md` y rellena la ficha.
   - Añade la fila a `INDICE.md` con estado `abierto` y su rama al árbol.
4. Si el análisis afina una hipótesis o abre otra, propón la entrada exacta para el registro de `HIPOTESIS.md` (identificador, texto, de cuál deriva y estado). Escríbela solo cuando el investigador la apruebe.
5. Propón el plan en la sección «Plan» de `PIZARRA.md`: qué filas entran, la medida, la comparación, la prueba y qué resultado cambiaría la decisión. Indica si es exploratorio o confirmatorio. Espera el visto bueno y anota la fecha de aprobación.
6. Si el investigador quiere saber cómo lo midieron otros antes de fijar el plan, delega en el subagente `bibliografo`. Escribirá `BIBLIOGRAFIA.md`. No lo lances sin que lo pida.

## Fase 1 · Exploración

- Si los datos no se han explorado, o han cambiado sus huellas, delega en el subagente `explorador-datos`. Pásale la ruta de la carpeta del análisis y los archivos de datos.
- Si otro análisis ya exploró esos mismos datos, enlaza su `EXPLORACION.md` en lugar de repetirla.
- Al volver, resume lo que encontró en cinco líneas y hazle al investigador las preguntas que dejó en `PIZARRA.md`. Anota sus respuestas en «Respuestas del investigador»; fijan cómo se tratan los datos en este análisis y en los que deriven de él.

## Fase 2 · Preprocesamiento

- Se hace en la conversación: cada exclusión, transformación o imputación es una decisión del investigador. Propón cada una con cuántas filas afecta y espera respuesta.
- Código en `01_preprocesado.py`; la tabla resultante, en `tablas/`. Nunca escribas en `datos/`.

## Fase 3 · Análisis

- Código en `02_analisis.py`.
- Da cada resultado con el efecto, su incertidumbre (IC 95 %), n y la unidad de análisis; añade p si hay contraste.
- Comprueba los supuestos de cada prueba y anota el resultado.
- Si hay modelos predictivos: separa entrenamiento y prueba antes de cualquier ajuste, separa por grupo cuando haya repeticiones (paciente, animal, proteína) y no uses el conjunto de prueba para elegir nada.
- Fija la semilla si hay azar.
- Si un resultado sugiere otro análisis, no lo hagas aquí: apúntalo en «Posibles derivaciones».
- Cualquier cambio respecto al plan aprobado va a «Desviaciones del plan», con el motivo.

## Fase 4 · Figuras

- Código en `03_figuras.py`; las figuras, en `figuras/`, en PNG a 300 ppp y en PDF.
- Cada figura responde a una pregunta y lleva título, ejes con unidades y n.
- Si hay pocos datos, muestra los puntos individuales además del resumen.
- Usa una paleta apta para daltonismo. Si está disponible la skill `dataviz`, síguela.

## Fase 5 · Revisión

- Delega en el subagente `revisor` con la ruta de la carpeta. Escribirá `REVISION.md`.
- Enseña al investigador primero los hallazgos críticos. Corrige solo lo que él decida y anótalo.
- Ofrece, sin lanzarlos, el subagente `bibliografo` para comparar el resultado con lo publicado y el `panel-revisores` para discutir la conclusión. Si se usan los dos, primero el bibliógrafo: el panel lee su `BIBLIOGRAFIA.md`.

## Cierre

1. Completa `INFORME.md`, incluido el resumen de la revisión.
2. En `INDICE.md`: estado (`vigente`, `superado por ANN` o `descartado`), resultado en una línea y árbol actualizado. Si este análisis supera a otro, cambia también el estado del anterior.
3. Añade la entrada a `contexto/DECISIONES.md` con el enlace a `INFORME.md`.
4. Propón guardar la versión con Git: un commit y la etiqueta `ANN`, que ya figura en el informe. Si la carpeta no es un repositorio, propón crearlo. No hagas nada sin el visto bueno.

## Reglas

- Un análisis cerrado no se modifica. Si algo cambia, se abre otro que deriva de él.
- El código que usan varios análisis va en `analisis/comun/`. Los análisis lo importan, no lo copian. La etiqueta Git de cada análisis guarda la versión de `comun/` que usó.
- Los scripts se ejecutan desde la raíz del proyecto (`.venv/bin/python analisis/ANN_.../02_analisis.py`) y usan rutas relativas a ella.
- Los datos se inspeccionan con código, nunca se abren enteros.
- `tablas/` no se guarda en Git porque puede contener datos del investigador: se regenera con los scripts. Las figuras y los informes sí se guardan.
