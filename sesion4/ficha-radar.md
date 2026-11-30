# Ficha: radar de convocatorias

> Una tarea semanal que busca convocatorias para tu grupo, comprueba los plazos en la página oficial y te dice qué ha cambiado.

## Qué hace

Cada semana (por ejemplo, los lunes a las 9:00), Claude:

1. Busca convocatorias abiertas o que abran pronto.
2. Comprueba plazo, importe y requisitos en la **página oficial**.
3. Actualiza una tabla, `convocatorias.csv`.
4. Te deja un informe corto: nuevas, cambios, las que vencen, las descartadas y lo que no pudo consultar.

**Claude busca y propone; tú decides.** No presenta solicitudes, no se registra en ningún sitio y no escribe a nadie.

---

## Antes de empezar

- [ ] La app de Claude, pestaña **Code**.
- [ ] Una carpeta vacía llamada `radar-convocatorias`, abierta en Claude. Ahí se guardan tu perfil y la tabla. **Sin la tabla, Claude no puede saber qué es nuevo:** cada ejecución empieza de cero.
- [ ] Tu perfil: línea de investigación, palabras clave en español e inglés, puesto y fecha de defensa de la tesis.

La tarea se ejecuta con la app abierta y el ordenador encendido. No escribas ideas sin publicar ni datos de otras personas.

---

## Paso 1 · Instala la skill

El radar es una skill: un archivo de texto con el procedimiento, el mismo para todos. Se instala igual que TheAIWriter. En la pestaña **Code**, escribe estas dos órdenes, una cada vez:

```text
/plugin marketplace add mikelval82/hero-skills
```

```text
/plugin install radar-convocatorias@hero
```

Cierra Claude del todo y vuelve a abrirlo.

Antes de usarla, léela: son las instrucciones que Claude va a seguir. Está en [github.com/mikelval82/hero-skills](https://github.com/mikelval82/hero-skills/blob/main/plugins/radar-convocatorias/skills/radar-convocatorias/SKILL.md).

✔ Al escribir `/plugin` aparece `radar-convocatorias@hero` instalado.

## Paso 2 · Tu perfil

En la carpeta `radar-convocatorias`, crea `perfil.md` con este texto y cambia lo que va entre `[corchetes]`:

```
# Mi perfil para el radar de convocatorias

- Línea: [p. ej. resistencia a antibióticos]
- Palabras clave: [español e inglés]
- Puesto y entidad: [p. ej. doctor contratado, IP emergente, IDiBE-UMH]
- Defensa de la tesis: [mes y año]
- Horizonte: abiertas o que abran en los próximos 4 meses
- Importe mínimo: 10.000 €
- Fuentes propias: [webs de tu campo, si las hay]
```

La skill ya revisa el SGI de la UMH, la AEI, el ISCIII, la Generalitat, la BDNS, "la Caixa" y la Comisión Europea. En «Fuentes propias» van solo las que añadas tú.

## Paso 3 · Pruébalo a mano

En una conversación abierta en esa carpeta, escribe:

> «Busca convocatorias para mi perfil.md.»

Deja que termine. Puede tardar varios minutos. Después, comprueba **dos** cosas:

1. Abre el enlace de **dos plazos** y mira si coinciden.
2. Lee las **descartadas**: ¿quitarías alguna de ahí?

✔ Existe `convocatorias.csv` y los dos plazos coinciden con la página oficial.

## Paso 4 · Crea la tarea

**Desde la misma conversación:** la tarea trabaja en la carpeta desde la que la creas.

> «Crea una tarea programada, los lunes a las 9:00, que aplique la skill radar-convocatorias con el perfil.md de esta carpeta. Guarda la tabla en esta carpeta, con su ruta completa.»

Dale permiso solo para buscar en la web y escribir en esa carpeta. Mira en qué modo de permisos se ha guardado: en modo Auto trabaja sin preguntarte. Ejecútala una vez: si se queda parada, está esperando una aprobación.

✔ La tarea aparece en tu lista y ha terminado una vez.

---

## Cómo trabaja con la tabla

- Lo que encuentra por primera vez entra como `nueva`. A la semana siguiente pasa a `vista`: así sabes qué ha llegado esta semana.
- Las previstas y sin publicar quedan `en vigilancia`. Las que no te sirven, `descartada`, con el motivo.
- Puedes poner tú el estado de una fila: `en análisis`, `preparando`, `presentada`, `concedida` o `denegada`. El radar no lo cambia.
- Nunca borra filas.

## Adaptarla

Lo tuyo va en `perfil.md`. Si quieres cambiar el procedimiento (otras fuentes, otros filtros, otro informe), abre el `SKILL.md`, cópialo y cámbialo: es texto. Para recibir las mejoras de la versión publicada: `/plugin marketplace update hero`.

---

## Lo que pasó en la prueba del 22/11/2026

Perfil ficticio: resistencia a antibióticos, seis años desde la tesis, IDiBE-UMH. Una sola ejecución a mano, con las instrucciones anteriores a esta ficha.

| Qué pasó | Qué cambiamos |
|---|---|
| [PID2026](https://sgi.umh.es/files/2026/10/Resumen-SGI_PID2026.pdf): el plazo oficial cerraba el 24/11, pero la entrega final al SGI era el 20/11 | El plazo interno manda |
| [OHAMR 2027](https://ohamr.eu/calls/joint-transnational-call-2027/), la más cercana al tema, se descartaba por pedir consorcio | Si falta algo que se puede conseguir, encaje medio |
| ISCIII y "la Caixa" no dejaron leer sus páginas | El informe dice siempre qué no pudo consultar |
| Para una misma convocatoria, un agregador daba 13/04/2027 y la [página oficial de HaDEA](https://hadea.ec.europa.eu/calls-proposals/development-innovative-antimicrobials-against-pathogens-resistant-antimicrobials_en), 17/02/2027 | Un agregador no confirma un plazo |
| Pedía «solo lo nuevo», pero no guardaba nada | La tabla es obligatoria |

Estos plazos son un ejemplo de ese día: **no los uses para decidir.**

Después se ejecutó como tarea semanal tres veces (22, 23 y 30/11), en Linux y en modo Auto, unos cinco minutos cada vez. No repitió filas y añadió solo lo nuevo, pero lo de la primera semana seguía marcado como «nueva»: por eso ahora pasa a «vista». El 30/11 se probó la skill publicada sobre la misma tabla: marcó lo visto, añadió tres convocatorias y detectó que OHAMR suma al ISCIII como financiador.

## Si algo falla

| Síntoma | Qué hacer |
|---|---|
| No encuentra nada | Añade sinónimos y términos en inglés |
| Demasiado ruido | Concreta la línea o sube el importe mínimo |
| Una web no carga | Ábrela tú; algunas bloquean a los asistentes |
| Dice cada semana que todo es nuevo | No está leyendo la tabla: mira que la tarea use esa carpeta |
| No encuentra la skill | Cierra Claude del todo y ábrelo; escribe `/plugin` y mira que esté instalada |
| Dudas si puedes solicitarla | Pregunta al SGI antes de descartarla |
