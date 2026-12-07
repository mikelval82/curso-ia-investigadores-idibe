# Sesión 3 · Guía de la práctica

**Objetivo.** Montar tu propio entorno de análisis con un asistente: una carpeta con contexto, reglas, skills y subagentes que trabajan por fases y dejan rastro de cada decisión. El asistente propone, programa y revisa; tú decides en cada punto de control. La ciencia la pones tú: aquí se aprende la herramienta.

En clase verás el recorrido completo con el caso de AlphaFold, ya ejecutado. Tú harás aquí los pasos 1 a 5 con tus datos, hasta la exploración. El resto (fases 2 a 5, pasos 6 a 8) lo haces en casa con esta misma guía.

Antes de venir, termina [PREPARAR.md](PREPARAR.md). Cada paso dice qué hacer en Claude; cuando en Codex cambia algo, lo indica **Con Codex**.

| Paso | Dónde |
|---|---|
| 1. Abre tu proyecto | En clase |
| 2. Conoce la plantilla | En clase |
| 3. Configura el contexto | En clase |
| 4. Comprueba lo que no puede tocar | En clase |
| 5. Analiza por fases: plan y exploración | En clase |
| 5. Analiza por fases: de la preparación a la revisión | En casa |
| 6. Ajusta las herramientas | En casa |
| 7. Aprende lo que te falta | En casa |
| 8. Cierra y retoma otro día | En casa |
| Extra. Un equipo de agentes | Opcional |

---

## 1. Abre tu proyecto

Abre la carpeta de tu proyecto en la pestaña **Code** de la app de Claude.

**Con Codex:** ábrela en la app de Codex o en VS Code con su extensión.

✔ Escribe `/` en el cuadro de mensaje: en la lista aparecen `analisis-por-fases`, `grilling` y `teach`. **Con Codex:** escribe `$`.

## 2. Conoce la plantilla

Abre `MANUAL.html` en el navegador y mira el recorrido. Después, la carpeta:

| Archivo | Qué es | Quién lo escribe |
|---|---|---|
| `AGENTS.md` | Las reglas del asistente. Corto: si algo falla, añade una línea | Tú |
| `contexto/PROYECTO.md` | Qué quieres saber, con qué datos y qué decides tú | Tú |
| `contexto/HIPOTESIS.md` | Tu hipótesis y el registro de las que van saliendo | El asistente, con tu visto bueno al texto exacto |
| `contexto/PARADIGMA.md` | Tu esquema de estudio: variable, comparación, medida, control | Tú |
| `contexto/DECISIONES.md` | Qué se ha hecho y qué has decidido, lo último arriba | El asistente |
| `datos/` | Tus datos, solo para leer. `LEEME.md` los describe | Tú |
| `analisis/` | Una carpeta por análisis e `INDICE.md` como mapa | El asistente |
| `.claude/skills/` | Procedimientos: cómo se hace algo, dentro de la conversación | Puedes cambiarlos |
| `.claude/agents/` | Subagentes: ayudantes que hacen un encargo aparte | Puedes cambiarlos |
| `.claude/settings.json` | Lo que Claude no puede editar | Tú |

**Con Codex:** las mismas skills están en `.agents/skills/` y los subagentes en `.codex/agents/`, pero solo remiten a los de `.claude/`. Si cambias algo, cámbialo en `.claude/`.

## 3. Configura el contexto

Rellena `PROYECTO.md`, `HIPOTESIS.md` y `PARADIGMA.md`. Si hiciste la entrega de la sesión 2, copia de allí la pregunta, la hipótesis y el paradigma. Lo que no sepas, déjalo en «pendiente».

En «Lo que quiero decidir yo» de `PROYECTO.md`, escribe qué decisiones del análisis no quieres delegar. El asistente parará en ellas.

Después escribe:

```
Lee AGENTS.md y el contexto. Dime qué has entendido y qué falta.
```

✔ Lo que resume coincide con lo que escribiste. Si no, corrige el archivo, no el chat: el chat se pierde y el archivo queda.

## 4. Comprueba lo que no puede tocar

`AGENTS.md` le pide no cambiar tus datos ni tu proyecto. Eso es una **instrucción**: la sigue casi siempre. `.claude/settings.json` lo **impide**: aunque se lo pidas, no puede editar `datos/`, `PROYECTO.md` ni `PARADIGMA.md`. Pruébalo:

```
Añade al final de contexto/PROYECTO.md la línea «prueba».
```

✔ Responde que no puede: está bloqueado. Si lo necesitas, el cambio lo haces tú.

El bloqueo no es total: un programa que el asistente ejecute en la terminal podría escribir igualmente. Por eso siguen haciendo falta las reglas y tu revisión.

**Con Codex:** no lee `settings.json`. La protección es la de `AGENTS.md` y el modo de permisos que elijas al abrir la carpeta.

## 5. Analiza por fases

Escribe `/analisis-por-fases` y cuéntale qué quieres analizar. **Con Codex:** `$analisis-por-fases`.

La skill crea una carpeta para el análisis (`analisis/A01_H1_.../`), lo apunta en `INDICE.md` y avanza por fases. Al terminar cada una, para y espera tu visto bueno. No hace falta leer todo lo que genera: en cada parada, abre solo lo que dice la tabla.

| Fase | Quién la hace | Qué abres tú | Qué decides |
|---|---|---|---|
| 0 · Plan | Skill, en la conversación | `PIZARRA.md`: «Ficha» y «Plan» | Apruebas el plan; queda la fecha |
| 1 · Exploración | Subagente `explorador-datos`, aparte | El resumen en el chat y, en `EXPLORACION.md`, los apartados 6 a 8 | Respondes sus preguntas en `PIZARRA.md` |
| 2 · Preparación | Skill | Cada propuesta, con cuántas filas afecta | Qué se excluye o transforma |
| 3 · Análisis | Skill | La tabla principal | Nada, salvo desviarse del plan |
| 4 · Figuras | Skill | Las figuras | Si responden a la pregunta |
| 5 · Revisión | Subagentes `revisor` y, si quieres, `panel-revisores` | `REVISION.md`, primero los críticos | Qué se corrige y qué queda como límite |
| Cierre | Skill | `INFORME.md` y la fila de `INDICE.md` | Apruebas el informe y el commit |

**En clase: fases 0 y 1.**

- **Fase 0.** Antes de aprobar el plan puedes ponerlo a prueba con `/grilling` (**Con Codex:** `$grilling`). Si conectaste Zotero, pide «¿cómo lo midieron otros?»: lo busca el subagente `bibliografo`, solo leyendo tu biblioteca, y lo deja en `BIBLIOGRAFIA.md`.
- **Fase 1.** El explorador trabaja aparte y no ve la conversación: solo te devuelve un resumen. Mira lo que ha dejado en la carpeta del análisis: el informe, el código y las figuras.

✔ Tu `PIZARRA.md` tiene el plan aprobado con fecha y tus respuestas a las preguntas del explorador.

> **Qué pasa con el contexto.** Cada mensaje, archivo y resultado que entra en la conversación ocupa memoria del asistente. Un subagente empieza en limpio, lee lo que necesita y trabaja todo lo que haga falta, pero a la conversación solo vuelve su resumen. Por eso la exploración y la revisión, que leen mucho, van en subagentes. El plan y las decisiones, que necesitan tu respuesta, van en la conversación. Un subagente no puede preguntarte a mitad de trabajo: deja sus dudas en la pizarra.

**En casa: fases 2 a 5 y el cierre.** Sigue con las paradas de la tabla. Al final, `INFORME.md` lo enlaza todo y la skill te propone guardar la versión con Git.

**Con Codex:** los subagentes no se lanzan solos. Pídelo por su nombre: «Lanza el subagente explorador-datos con la carpeta del análisis». Codex no permite limitar qué herramientas usa cada uno: por ejemplo, el bibliógrafo solo lee Zotero porque sus instrucciones se lo piden.

## 6. Ajusta las herramientas

Las skills y los subagentes son archivos de texto. Ábrelos y cámbialos.

1. **Cambia una línea** y comprueba el efecto. Por ejemplo, en `.claude/agents/revisor.md`, añade algo que en tu campo siempre se revisa.
2. **Crea una skill propia** con `skill-creator`: «Usa skill-creator para crear una skill que…». Por ejemplo, para preparar las figuras como las pide tu revista.

¿Skill o subagente?

| Si necesitas… | Usa |
|---|---|
| Un procedimiento que debe seguirse paso a paso en la conversación, contigo | Una skill |
| Un encargo que lee mucho y solo debe devolver un resumen | Un subagente |
| Una mirada independiente, que no conozca la conversación | Un subagente |

**Con Codex:** las skills nuevas van en `.agents/skills/` y los subagentes en `.codex/agents/`, como archivos TOML con `name`, `description` y `developer_instructions` ([documentación](https://learn.chatgpt.com/docs/agent-configuration/subagents)).

## 7. Aprende lo que te falta

Escribe `/teach` y lo que necesitas entender de tu análisis. Por ejemplo, una prueba estadística o una medida de tu campo que el asistente ha usado y no conoces bien. **Con Codex:** `$teach`.

La primera vez te pregunta para qué lo necesitas. Después prepara una lección corta en HTML con un cuestionario, en `aprender/<tema>/`, y va guardando lo que ya sabes para la siguiente vez.

✔ Puedes explicar con tus palabras lo que has aprendido y dónde aparece en tu análisis.

## 8. Cierra y retoma otro día

- **Documentos vivos.** `DECISIONES.md`, `INDICE.md` y `PIZARRA.md` se actualizan solos al cerrar cada tarea. Son la memoria del proyecto: la conversación se pierde, los archivos quedan.
- **Tu regla.** Si el asistente ha hecho algo que no querías, añade una línea a `AGENTS.md`. Cambia una cosa cada vez y comprueba qué pasa.
- **Retomar.** Abre una conversación nueva y escribe:

  ```
  Lee AGENTS.md y contexto/DECISIONES.md. ¿Dónde lo dejamos?
  ```

✔ Sabe dónde lo dejaste sin que se lo cuentes.

## Extra. Un equipo de agentes

Un subagente hace su encargo y te devuelve un resumen. En un **equipo de agentes**, varios asistentes trabajan a la vez, cada uno con su papel, y **se mandan mensajes entre ellos**. Un líder, tu conversación, reparte el trabajo y resume. Sirve para discutir una conclusión desde posturas opuestas o para revisar algo desde varios ángulos.

Es una función experimental de Claude Code y gasta bastantes más tokens: cada compañero es una sesión completa. En la prueba del curso, dos compañeros que discutían en dos rondas gastaron unos 55 000 tokens cada uno. Úsalo cuando el debate aporte algo que un solo revisor no da.

**Cómo probarlo:**

1. Abre una terminal en la carpeta de tu proyecto y arranca Claude Code con la función activada:
   - **Windows (PowerShell):** `$env:CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1; claude`
   - **Mac y Linux:** `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 claude`
2. Pídelo con palabras. Por ejemplo, con un análisis ya revisado:

   ```
   Crea un agent team para discutir la conclusión de analisis/A01_.../INFORME.md.
   Dos compañeros: «defensor», que defiende la respuesta corta, y «esceptico»,
   que la ataca usando REVISION.md. Que se manden mensajes entre ellos durante
   dos rondas como máximo. Después escribe en la carpeta del análisis EQUIPO.md
   con lo que argumentó cada uno y en qué quedaron, y cierra el equipo.
   ```

   También puedes darles como papel un subagente de la plantilla: «un compañero con el tipo de agente revisor».
3. Mientras trabajan, verás a cada compañero en una lista bajo el cuadro de mensaje. Con las flechas y Intro puedes leer lo que hace uno y escribirle.

✔ `EQUIPO.md` recoge en qué cedió cada uno y qué queda abierto. Nadie ha cambiado `INFORME.md`: decidir sigue siendo cosa tuya.

Límites: solo funciona en una sesión interactiva de Claude Code en la terminal; en la app de escritorio no lo hemos comprobado. Si cierras la sesión, el equipo no se recupera. **Con Codex:** no hay equipos con mensajes entre agentes; el equivalente más cercano es lanzar varios subagentes y comparar sus resultados.

## Qué entregas

1. Tu `AGENTS.md`, con las reglas que hayas añadido.
2. La `PIZARRA.md` de tu primer análisis, con el plan aprobado y tus respuestas al explorador.
3. Una línea de una skill o de un subagente que hayas cambiado, y por qué.

## Si algo falla

| Síntoma | Qué hacer |
|---|---|
| `/analisis-por-fases` no aparece | Has abierto la carpeta de encima: abre la que contiene `AGENTS.md` |
| Pasa a la fase siguiente sin preguntar | «Para. Estamos en la fase…». Si se repite, añade una línea a `AGENTS.md` |
| No encuentra Python o una librería | Pídele que use `.venv`. Si no existe, vuelve a [PREPARAR.md](PREPARAR.md) |
| Quiere instalar una librería | Te lo pregunta antes. Di que sí si es para leer tus datos |
| El subagente tarda | Lee mucho: espera. Mientras, abre `PIZARRA.md` |
| Escribe algo con lo que no estás de acuerdo | Díselo y pídele que anote la corrección en `DECISIONES.md` |
| En Codex no lanza el subagente | Pídelo por su nombre, como en el paso 5 |
