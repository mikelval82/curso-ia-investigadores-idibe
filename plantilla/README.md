# Plantilla para tu proyecto

Una carpeta básica para trabajar con un asistente en tu propia investigación. Es un punto de partida: cámbiala a tu gusto.

## Qué trae

```text
mi-proyecto/
├── AGENTS.md        Instrucciones para el asistente
├── CLAUDE.md        Le dice a Claude que lea AGENTS.md
├── contexto/
│   ├── PROYECTO.md      Qué quieres saber, con qué datos y cómo trabajas
│   ├── HIPOTESIS.md     Tu hipótesis y el registro de las que van saliendo
│   ├── PARADIGMA.md     Tu esquema de estudio (de la sesión 2)
│   └── DECISIONES.md    Qué se ha hecho y qué has decidido
├── datos/           Tus datos originales
├── analisis/        Una carpeta por análisis, con INDICE.md como mapa
├── aprender/        Lecciones de /teach, una carpeta por tema (se crea al usarla)
├── MANUAL.html      Cómo se usa el flujo de análisis, con diagramas
├── .claude/
│   ├── skills/      grilling, teach, analisis-por-fases, analisis-exploratorio
│   ├── agents/      explorador-datos, revisor, panel-revisores, bibliografo
│   └── settings.json  Lo que Claude no puede editar
├── .agents/skills/  Las mismas skills para Codex (remiten a .claude/skills/)
└── .codex/agents/   Los mismos subagentes para Codex (remiten a .claude/agents/)
```

`.claude`, `.agents` y `.codex` son carpetas ocultas. Si no las ves, en VS Code aparecen en la lista de archivos. Las instrucciones de verdad están en `.claude/`; las de Codex solo le dicen dónde leerlas, así que si cambias una skill o un subagente, cámbialo en `.claude/`.

## Analizar datos

Escribe `/analisis-por-fases` o pide «analiza los datos». El asistente abre una carpeta para el análisis, te pide el plan y avanza por fases: exploración, preprocesamiento, análisis, figuras y revisión. Para en cada punto donde decides tú. Abre `MANUAL.html` en el navegador para ver el recorrido.

Si conectaste Zotero en la sesión 1, el asistente puede consultar tu biblioteca, solo para leer. Pide «¿cómo lo midieron otros?» al preparar el plan, o «compara el resultado con lo publicado» antes de cerrar: lo hace el subagente `bibliografo` y lo deja en `BIBLIOGRAFIA.md`.

## Empezar

1. Extrae el ZIP y cambia el nombre de la carpeta por el de tu proyecto.
2. Rellena `contexto/`. Si hiciste la entrega de la sesión 2, copia de allí la hipótesis y el paradigma.
3. Copia tus datos en `datos/`.
4. Abre la carpeta en VS Code y, dentro, Claude Code. También puedes abrirla en la pestaña **Code** de la app de Claude.
5. Escribe:

   ```
   Lee AGENTS.md y el contexto. Dime qué has entendido y qué falta.
   ```

6. Comprueba que lo que dice coincide con lo que escribiste.

## Poner a prueba tu plan

Escribe `/grilling` y cuéntale qué quieres hacer. Te preguntará hasta que quede claro.

Con Codex, escribe `$grilling` o elígela con `/skills`.

La skill es de [Matt Pocock](https://github.com/mattpocock/skills), sin modificar. Es un archivo de texto: ábrelo y cámbialo si quieres que pregunte de otra forma. Conserva su `LICENSE.txt`.

## Aprender algo que necesitas

Escribe `/teach` y lo que quieres entender (en Codex, `$teach`). Te pregunta para qué lo necesitas y prepara lecciones cortas en HTML con un cuestionario, en `aprender/<tema>/`. Va guardando qué has aprendido para la siguiente vez. También es de [Matt Pocock](https://github.com/mattpocock/skills); la única adaptación es la carpeta `aprender/`.

## Lo que Claude no puede tocar

`.claude/settings.json` impide a Claude editar `datos/`, `contexto/PROYECTO.md` y `contexto/PARADIGMA.md`, aunque se lo pidas. Es más fuerte que una línea de `AGENTS.md`: una instrucción se puede saltar por error; un permiso, no. Aun así, no es un candado total: un programa que el asistente ejecute en la terminal podría escribir ahí. Codex no lee este archivo: con Codex, la protección es la de `AGENTS.md` y el modo de permisos que elijas.

## Retomar otro día

Abre una conversación nueva y escribe:

```
Lee AGENTS.md y contexto/DECISIONES.md. ¿Dónde lo dejamos?
```

Así no dependes de recordar el chat anterior.

## Cambiar la plantilla

`AGENTS.md` es tuyo. Si el asistente hace algo que no quieres, añade una línea. Si una línea no sirve, bórrala. Cambia una cosa cada vez y comprueba qué pasa.

## Guardar versiones

Si usas Git, `.gitignore` deja fuera `datos/` y las carpetas `tablas/` de cada análisis, porque pueden contener tus datos. Las tablas se regeneran ejecutando los scripts del análisis. Haz una copia de seguridad de `datos/` por tu cuenta.
