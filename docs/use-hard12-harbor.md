# Guía para ejecutar Hard12 con Harbor

Este documento explica el procedimiento para preparar, ejecutar y revisar una evaluación de harness + LLM con el benchmark Hard12 mediante Harbor.

**Harbor** es un framework para evaluar agentes: prepara entornos aislados, ejecuta el agente elegido, lanza los verificadores y recoge resultados y logs. En este setup utiliza Docker, con un entorno independiente por intento. Véase la [documentación oficial de Harbor](https://docs.harborframework.com/core-concepts).

**Hard12** reúne 12 tareas de programación de distintos proyectos y lenguajes, seleccionadas y revisadas por Ibragim Badertdinov. Cada tarea contiene una instrucción, un entorno y pruebas automáticas ocultas. Un intento cuenta como resuelto cuando obtiene reward 1. El protocolo de su leaderboard utiliza tres intentos independientes por tarea, 36 ejecuciones en total. Referencias: [dataset Hard12](https://hub.harborframework.com/orgs/ibragim-badertdinov/datasets/hard12/latest/readme) y [resultados publicados](https://ibragim.dev/leaderboard-v2/).

## Harbor Setup

El setup puede ejecutarse en la máquina local o en un servidor remoto al que se acceda por SSH. Docker, Harbor y los archivos del harness deben estar en la máquina que ejecutará la evaluación. El modelo puede servirse desde una API externa; en ese caso no se necesita GPU local.

La preparación consiste en:
1. Comprobar Docker, la versión de Python requerida por Harbor y los recursos disponibles, especialmente disco para las imágenes.
2. Crear un entorno virtual e instalar una versión fijada de Harbor. Usar Harbor 0.27.0 para seguir esta guía.
3. Colocar el adaptador en `adapter/` y el flujo y sus archivos de configuración en `harness/`, junto con el wheel de Skiller que se instalará dentro de cada sandbox. No se copia el entorno virtual entre máquinas.
4. Preparar proveedor, modelo y autenticación. La variable de la clave debe estar disponible en el proceso que lanza Harbor y pasarse explícitamente al agente dentro del contenedor, sin incorporarla a imágenes o archivos compartidos.
5. Seleccionar una versión fija de Hard12 y conservar los metadatos de las tareas descargadas. Seleccionar `ibragim-badertdinov/hard12@v1.0.3` y evitar `latest` para mantener estable el conjunto de tareas.

Jerga básica:
- **Task:** una tarea con instrucción, entorno y verificador.
- **Trial:** un intento independiente del agente sobre una tarea.
- **Job:** una ejecución de Harbor que agrupa uno o más trials y sus resultados.

Para instalación, opciones y otros proveedores de entornos, consultar el [quick start](https://docs.harborframework.com/getting-started/quick-start) y la documentación de [agentes instalados](https://docs.harborframework.com/agents/custom-agents#installed-agent).

## Hard12 task

Las tareas abarcan reparación de software y cambios funcionales en Python, TypeScript, JavaScript, Go, OCaml y Elixir. Las instrucciones y revisiones exactas se consultan en la [lista de tareas de Hard12](https://hub.harborframework.com/orgs/ibragim-badertdinov/datasets/hard12/latest/tasks).

| Tarea | Trabajo principal | Límite de la tarea | Límite Hard12 | Límite del evaluador |
|---|---|---:|---:|---:|
| `batched-eval-parity` | Evaluación por lotes de LLM, Python | 8 h | 2 h | 15 min |
| `react-lead-form` | Formulario web, TypeScript | 8 h | 2 h | 15 min |
| `claude-code-by-agents-recursive-delegation` | Delegación de agentes, TypeScript | 90 min | 22:30 | 30 min |
| `csstree-shorthand-expansion-compression` | Procesamiento de CSS, JavaScript | 90 min | 22:30 | 30 min |
| `happy-dom-deterministic-intersectionobserver` | Comportamiento del DOM, TypeScript | 90 min | 22:30 | 30 min |
| `helm-array-merge-strategies` | Estrategias de mezcla, Go | 90 min | 22:30 | 30 min |
| `sqlfmt-create-table-ddl-formatting` | Formato SQL, Python | 90 min | 22:30 | 30 min |
| `termenv-preserve-ansi-resets` | Salida de terminal, Go | 90 min | 22:30 | 30 min |
| `marimo-team__marimo-9754-noleak` | Notebooks y SQL, Python | 50 min | 12:30 | 50 min |
| `jeong-sik__masc-13209` | Runtime de agentes, OCaml | 90 min | 22:30 | 60 min |
| `agentjido__req_llm-908` | Cliente LLM, Elixir | 90 min | 22:30 | 60 min |
| Navidrome | Servidor de música, Go | 50 min | 12:30 | 50 min |

Todos los límites son por intento.
- **Límite de la tarea:** duración máxima para resolverla, definida por quien prepara o mantiene la tarea en `task.toml`, mediante `[agent].timeout_sec`.
- **Límite del evaluador:** duración máxima de la evaluación y/o ejecución de tests, estipulada por cada tarea en su archivo `task.toml`, en `[verifier].timeout_sec`.
- **Límite Hard12:** el [README oficial del dataset Hard12 en Harbor Hub](https://hub.harborframework.com/orgs/ibragim-badertdinov/datasets/hard12/latest/readme) indica que el autor utilizó ×0,25 para reducir de 8 a 2 horas el plazo de Batched y React. Aquí también aplicaremos ×0,25 a las demás tareas, al no disponer del límite exacto usado en la referencia: 90 minutos quedan en 22 min 30 s y 50 minutos en 12 min 30 s. Estos últimos son límites adoptados para esta guía, no confirmados por el autor.


### Tiempos observados con el harness de Skiller

Las mediciones siguientes utilizan DeepSeek V4.1 Flash 1017, seleccionado mediante el identificador `deepseek-flash`. Setup comprende preparación del entorno e instalación/configuración de Skiller. Las tres primeras columnas son **promedios por un intento**, no sumas de tres. La última aproxima la duración de una tanda de tres intentos paralelos a partir del intento observado más lento.

| Tarea | Setup observado | Skiller observado | Evaluador observado | Tanda de tres en paralelo |
|---|---:|---:|---:|---:|
| Batched eval parity | 0:51 | 16:17 | 1:16 | 24:06 |
| React lead form | 1:00 | 10:51 | 1:05 | 14:29 |
| Delegación recursiva | 0:40 | 5:41 | 0:24 | 7:31 |
| CSS tree | 0:43 | 9:16 | 0:23 | 11:28 |
| Happy DOM | 0:42 | 17:20 | 0:32 | 21:31 |
| Helm | 1:04 | 15:18 | 2:52 | 20:51 |
| SQLfmt | 0:42 | 19:49 | 1:37 | 24:52 |
| Termenv | 0:47 | 6:30 | 0:35 | 8:41 |
| Marimo | 0:58 | 12:30 | No especificado | 14:07 |
| MASC | 0:44 | 19:05 | 0:44 | 23:25 |
| req_llm | 0:48 | 22:30 | No especificado | 23:50 |
| Navidrome | 4:51 | 8:11 | 0:37 | 17:17 |

Con una tarea cada vez y sus tres intentos paralelos, la base observada para las 12 tandas es de **3 h 32 min**. Conviene reservar **4–4,5 horas**, con imágenes disponibles y los mismos límites. No incluye descargas previas de imágenes ni todo el gasto de coordinación y limpieza. Los tiempos incluyen intentos que agotaron su límite; ampliarlo puede aumentar la duración.

## Ejemplo básico: una tarea, un intento

### Setup inicial

- Docker instalado y activo.
- Harbor 0.27.0 instalado.
- Espacio disponible para la imagen de la tarea.
- Agente: OpenCode, instalado automáticamente por Harbor.
- Modelo: DeepSeek V4.1 Flash 1017 (`deepseek/deepseek-flash`).
- API key en `DEEPSEEK_API_KEY`, disponible para Harbor y el contenedor del agente.

### Descargar tareas

```bash
harbor download ibragim-badertdinov/hard12@v1.0.3
```

### Configuración del intento

Ejecutar Helm una vez con OpenCode y DeepSeek V4.1 Flash 1017. La variable `DEEPSEEK_API_KEY` debe estar definida.

```bash
harbor run \
  -d ibragim-badertdinov/hard12@v1.0.3 \
  -i ibragim-badertdinov/helm-array-merge-strategies \
  -a opencode \
  -m deepseek/deepseek-flash \
  --ae 'DEEPSEEK_API_KEY=${DEEPSEEK_API_KEY}' \
  --allow-agent-host api.deepseek.com \
  --agent-timeout-multiplier 0.25 \
  --cpus limit --memory limit \
  -k 1 -n 1 \
  --job-name helm-opencode-deepseek-01
```

Referencia: [ejecución de evaluaciones con Harbor](https://docs.harborframework.com/getting-started/quick-start). Opciones disponibles: `harbor run --help`.

### Ver en el visor web (opcional)

El comando anterior inicia el test. En otra terminal, abrir el visor:

```bash
harbor view jobs --host 127.0.0.1 --port 8090
```

Acceder a http://localhost:8090 y seleccionar `helm-opencode-deepseek-01`.

Para acceso directo desde una red autorizada, iniciar el visor con `--host 0.0.0.0` y abrir `http://<IP-del-servidor>:8090`.

Referencia de opciones: `harbor view --help`.

### Resultado

- **Consola:** Harbor muestra el resumen al terminar.
- **Visor web:** seleccionar el job para ver cada intento, recompensa y errores.
- **Archivos:** en `jobs/helm-opencode-deepseek-01/`, el `result.json` contiene el resumen; cada intento tiene su propio `result.json` y logs del verificador.

**Reward 1 = aprobado; reward 0 = no aprobado.** Las excepciones se muestran aparte.
