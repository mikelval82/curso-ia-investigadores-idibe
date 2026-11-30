# Skills del curso

| Skill | Autor | Para qué | Cómo se consigue |
|---|---|---|---|
| [grilling](#grilling) | [Matt Pocock](https://github.com/mattpocock/skills), MIT | Poner a prueba un plan, una decisión o una idea | Viene dentro de los ZIP de las sesiones 2 y 3 y de la plantilla. Está copiada aquí |
| [radar-convocatorias](#radar-convocatorias) | [mikelval82](https://github.com/mikelval82/hero-skills), MIT | Buscar convocatorias para tu perfil y comprobar los plazos | Se instala como plugin. No está copiada aquí |

**Por qué una está aquí y la otra no.** grilling es una versión fija de otro autor que necesitas desde la sesión 2: viaja dentro de la carpeta de la práctica, sin instalar nada, y funciona igual en Codex. El radar se va mejorando: tiene un solo original, en [hero-skills](https://github.com/mikelval82/hero-skills), y quien lo instala recibe las mejoras.

**Lee siempre una skill antes de usarla:** son instrucciones que Claude va a seguir.

## grilling

Versión 1.2.3, sin modificar y con su licencia MIT. Claude te pregunta hasta que el plan queda claro.

### Usarla

- **En una práctica:** la sesión 2 la trae en `skills/grilling/`, y allí se le pide a Claude que la lea. La sesión 3 y la [plantilla](../plantilla/README.md) la traen en `.claude/skills/grilling/`, para usar `/grilling`.
- **En otro proyecto con Claude Code:** copia la carpeta en `.claude/skills/` y escribe `/grilling`.
- **Con Codex:** `/grilling` no aparece. Pídele: «Lee `.claude/skills/grilling/SKILL.md` y aplícalo a mi plan».

### Modificarla

Una skill es un archivo de texto, `SKILL.md`. Ábrelo, cambia lo que quieras y prueba otra vez. Por ejemplo:

| Original | La tuya |
|---|---|
| «Ask the whole frontier in one round» | «Pregunta de una en una, cinco preguntas como mucho, en español» |

Cambia una cosa cada vez y comprueba si hace lo que esperabas. Si compartes tu versión, conserva `LICENSE.txt`.

## radar-convocatorias

Busca convocatorias de financiación para tu perfil, comprueba plazo, importe y requisitos en la página oficial y lleva una tabla que distingue lo nuevo de una semana a otra. No presenta nada ni escribe a nadie.

### Usarla

- **Con Claude:** en la pestaña Code, `/plugin marketplace add mikelval82/hero-skills` y después `/plugin install radar-convocatorias@hero`. La [ficha de la sesión 4](../sesion4/ficha-radar.md) explica el perfil y la tarea semanal.
- **Con Codex:** descarga [hero-skills](https://github.com/mikelval82/hero-skills), copia su `SKILL.md` en tu carpeta y pídele: «Lee SKILL.md y aplícalo con mi perfil.md».

### Modificarla

Lo tuyo va en `perfil.md`. Para cambiar el procedimiento, copia el [`SKILL.md`](https://github.com/mikelval82/hero-skills/blob/main/plugins/radar-convocatorias/skills/radar-convocatorias/SKILL.md) y edítalo como grilling.
