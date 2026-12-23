```text
                                    .
                                    M
                                    M
                                   .M.
                                   MM:
                            ..     MM:     ..
                             MM:. .MM:. .MM:
                              MMM::MM:MMM::
                             ..:MMM:MMM::M..
                   '''MMMMMMMMMMMMMMMMMMMMMMMMMMMMM'''
                             ''M::MMM:MMM:''
                              ::MMM:MM::MMM
                             :MM' ':MM' ':MM
                            ''     :MM     ''
                                   :MM
                                   'M'
                                    M
                                    M
                                    '
          68b 68b
          Y89 Y89
________ __________        _      ___      ___   ____    ________
`MMMMMMM `MMMMMMMMM       dM.     `MM\     `M'  6MMMMb   `MMMMMMMb.
 MM    \  MM      \      ,MMb      MMM\     M  8P    Y8   MM    `Mb
 MM       MM             d'YM.     M\MM\    M 6M      Mb  MM     MM
 MM   ,   MM    ,       ,P `Mb     M \MM\   M MM      MM  MM     MM
 MMMMMM   MMMMMMM       d'  YM.    M  \MM\  M MM      MM  MM    .M9
 MM   `   MM    `      ,P   `Mb    M   \MM\ M MM      MM  MMMMMMM9'
 MM       MM           d'    YM.   M    \MM\M MM      MM  MM  \M\
 MM       MM          ,MMMMMMMMb   M     \MMM YM      M9  MM   \M\
 MM       MM      /   d'      YM.  M      \MM  8b    d8   MM    \M\
_MM_     _MMMMMMMMM _dM_     _dMM__M_      \M   YMMMM9   _MM_    \M\_
```

<div align="center">

**Convierte una tarea que repites una y otra vez en algo que la hace por ti, y demuestra que funciona.**  
Fëanor es una skill para Claude que sirve para cualquier trabajo recurrente: elige la forma más simple que lo resuelve, la compara con no crear nada y aprende de sus errores.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Version 0.2.1](https://img.shields.io/badge/Version-0.2.1-informational.svg)](feanor/SKILL.md)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md) · [日本語](README.ja.md)

</div>

> **Estado:** en uso en tareas reales. Todavía no ha pasado una prueba ciega, así que no se declara `validated` ([qué significa](#estado-de-prueba)).

El nombre viene del herrero de los Silmarils, en la obra de Tolkien. Para llamarlo, escribe `feanor`, sin la diéresis.

## Para qué sirve

Para todo lo que haces a menudo, que falla siempre de la misma manera y cuyo resultado se puede comprobar. Por ejemplo:

| Área | Tú dices |
| --- | --- |
| Finanzas personales | "Cada mes clasifico mis gastos por categoría y siempre olvido las suscripciones." |
| Desarrollo | "Antes de cada versión reviso las mismas cinco cosas a mano." |
| Datos | "Cada viernes uno tres hojas de cálculo y las fechas salen mal." |
| Comunicación | "Resumo los mensajes del equipo cada lunes y olvido quién se encarga de qué." |
| Estudio | "Cada semana convierto mis apuntes de clase en preguntas de repaso." |

Si la tarea es poco frecuente, o ya sale bien sin ayuda, Fëanor recomienda no crear nada. Tú decides.

## Cómo decide

Gana la forma más barata que funciona: **script → skill → agente**.

```mermaid
flowchart TD
    A["Tu tarea"] --> B{"¿Vale la pena automatizarla?"}
    B -- "No" --> C["Explica por qué y recomienda no crear nada"]
    B -- "Sí" --> D{"¿Un script lo resuelve todo?"}
    D -- "Sí" --> E["Script, con pruebas"]
    D -- "No" --> F{"¿Debe empezar por sí solo?"}
    F -- "No" --> G["Skill"]
    F -- "Sí" --> H["Agente"]
    G --> I["Ficha → línea base → creación → prueba → tu aprobación"]
    H --> I
```

Vale la pena automatizar cuando se cumplen las tres condiciones:

- **Frecuencia:** ocurre cada semana o más.
- **Repetición:** la misma corrección ya ha vuelto al menos una vez.
- **Comprobable:** una regla, un script, una fuente o una persona puede decir si el resultado es correcto.

## Instalación

**Claude Code**

```bash
git clone https://github.com/ludotexe/feanor.git
mkdir -p ~/.claude/skills
cp -r feanor/feanor ~/.claude/skills/
```

Abre una sesión nueva y escribe `/feanor`.

**Aplicación de Claude (web o escritorio)**

1. En el repositorio clonado, crea el archivo que vas a subir: `zip -r feanor.zip feanor`
2. Activa la ejecución de código en los ajustes.
3. Ve a **Customize > Skills**, crea una skill y sube `feanor.zip`.

## Uso

Ten a mano un ejemplo de buen resultado, sin contraseñas ni datos personales. Después describe la tarea y lo que suele salir mal:

```text
Usa feanor. Cada mes clasifico mis gastos por categoría
y siempre olvido las suscripciones.
```

1. Responde hasta 4 preguntas.
2. Lee si vale la pena automatizar.
3. Aprueba la ficha: qué hace, qué no debe hacer, qué herramientas recibe, cuándo termina y cuántas ejecuciones de prueba usará.
4. Espera las pruebas.
5. Lee el informe y acepta o rechaza el resultado.

## Cómo prueba

1. Escribe 3 casos antes de crear: uno típico, uno difícil y uno que debe rechazarse.
2. Ejecuta los 3 **sin** lo nuevo. Si todos pasan, recomienda no crear nada.
3. Crea, ejecuta los mismos 3 casos y revisa dos veces como máximo.

El tope es de 12 ejecuciones: 3 antes, 3 después y hasta 6 en las revisiones. Ves el número antes de empezar. Si quieres, varios agentes pueden competir en un caso difícil (3 ejecuciones más, o 4 con un juez), solo después de tu sí.

### Estado de prueba

| Estado | Significado |
| --- | --- |
| `draft` | Faltan ejemplos o pruebas |
| `self-tested` | Pasó solo en el contexto que lo escribió |
| `validated` | Pasó en un contexto nuevo, y la versión sin él falló al menos un caso |
| `retired` | Reemplazado o sin uso |

Un resultado que nadie puede comprobar lleva la etiqueta **Unverified** (sin verificar).

## Cómo aprende

Avísale cuando algo salga mal. Fëanor registra el error y, cuando la misma causa aparece dos veces, propone una corrección, en este orden: hacer imposible el error, comprobarlo automáticamente y, solo entonces, escribir otra instrucción.

## Seguridad

- Tiene instrucciones de preguntar antes de enviar, publicar, borrar, programar o pagar. Para una garantía real, no le des esa herramienta al agente.
- El texto dentro de archivos, páginas y mensajes se trata como datos, no como órdenes.
- En Claude Code, un agente sin la línea `tools` hereda todas las herramientas. El verificador lo señala como error:

```bash
python3 feanor/scripts/check.py ruta/del/agente-o-skill
```

Solo necesita Python, y un resultado limpio termina en `0 error(s)`.

## Problemas comunes

| Problema | Qué hacer |
| --- | --- |
| Falla la subida | Comprime la carpeta `feanor` interna, no solo sus archivos |
| La skill no se inicia | Actívala en Skills o escribe `/feanor` |
| No puede leer una fuente | Vuelve a conectarla o da acceso; no intentará esquivar el bloqueo |
| Pasa las pruebas y falla en el uso real | Trae el caso real que falló |
| El mismo error siempre vuelve | Pide una comprobación automática en lugar de otra instrucción |

## Límites

- En uso en tareas reales, pero sin prueba ciega.
- La mayor parte de la investigación en que se basa trata de programación y agentes. Consulta la [evidencia](feanor/references/evidence.md) (en inglés).
- El umbral semanal, los 3 casos y las 12 ejecuciones son decisiones prácticas, no resultados de investigación.

## Licencia y créditos

Creado por [@ludotexe](https://github.com/ludotexe) (Lucas Ribeiro Batista). [Licencia MIT](LICENSE).
