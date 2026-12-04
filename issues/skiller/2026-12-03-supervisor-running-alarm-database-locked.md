# Agente supervisor sin progreso y alarma fallida por bloqueo de base de datos

## Identificación

- **Agente afectado (run_id):** `3d7653ae-f678-4fb3-8ec9-7a945bded974`.
- **Paso del agente:** `supervisor`.
- **Alarma asociada (run_id):** `8bd7d14e-97f9-4456-bcee-4e3ef2831178`.
- **Flujo de alarma:** `agents/alarm/alarm.yaml`, paso `schedule`.
- **Repositorio:** `/home/max/develop/harbor-hard12`.
- **Recopilación (UTC):** 2026-12-03T13:10:19.986329+00:00.

## Tarea e impacto

El agente supervisaba una serie completa Hard12 de 36 intentos con Skiller y `deepseek-flash`. Su última instrucción de alarma pedía consultar `logs/skiller/full-series-plan.json` y `logs/skiller/full-series-state.json`, revisar resultados, errores y recursos, y continuar los lotes tras las comprobaciones correspondientes.

El supervisor permanece en `RUNNING`, con `wait_type: none`, aunque su último evento persistido es `AGENT_FINAL_ASSISTANT_MESSAGE` (secuencia 339). En las consultas realizadas no avanzó esa secuencia. La alarma que debía reactivarlo terminó en `FAILED` con `database is locked`. El lote 2 ya presenta resultado final, pero no hay una revisión posterior en los eventos del supervisor consultados.

## Cronología observada

Las horas siguientes son las registradas por los eventos del runtime (sin zona explícita en esos campos):

| Hora, 2026-12-03 | Evidencia |
|---|---|
| 12:46:46 | Supervisor solicita alarma con demora de 300 segundos. |
| 12:46:47 | Creación de la alarma; devuelve `CREATED`, PID 210392. |
| 12:46:50 | La alarma inicia el paso `schedule`. |
| 12:46:58 | Última respuesta final del supervisor: anuncia próximo control en 5 minutos. |
| 12:47:01 | Alarma registra `STEP_ERROR`: `database is locked`. |
| 12:47:10 | Alarma registra `RUN_FINISHED`, estado `FAILED`, mismo error. |

A las 13:09:44 UTC, el supervisor seguía en la secuencia 339: más de 22 minutos desde su último evento, si las marcas del runtime se interpretan en UTC.

## Resultado esperado frente al observado

- **Esperado:** terminar el turno, quedar disponible para recibir la notificación y efectuar el control aproximadamente 300 segundos después, continuando la supervisión o pausando ante incidencias.
- **Observado:** la alarma falla antes de esa demora; el supervisor conserva `RUNNING` y `wait_type: none`, sin nuevos eventos.
- **Lote 2:** 6 intentos completados, ninguno activo; CSS Tree obtiene recompensa 1 en sus 3 intentos; Marimo registra 3 `AgentTimeoutError` y recompensa 0. Estos timeouts son incidencias del benchmark, no evidencia de la causa del bloqueo del runtime.

## Diagnóstico y límites

**Confirmado:** fallo de la alarma por `database is locked` y ausencia de progreso persistido del supervisor después de su respuesta final.

**No confirmado:** qué proceso o transacción bloqueó la base de datos, si ese bloqueo causó también el estado `RUNNING` del supervisor y si su worker sigue vivo. No se ha inspeccionado la base de datos ni obtenido una traza interna del bloqueo. El estado por sí solo no demuestra que el proceso esté ejecutando trabajo.

Las fechas de `result.json` del lote carecen de zona y no son directamente comparables con `date -u`; se conservan literalmente en la evidencia, sin usarlas para establecer la cronología UTC.

No se han enviado entradas al agente, programado nuevas alarmas, reiniciado procesos ni modificado resultados. La recopilación usa consultas de estado, eventos y lectura del resultado persistido.

## Evidencia recopilada

Salidas obtenidas mediante las consultas siguientes durante la recopilación. El resultado del lote es un extracto; los eventos mostrados son los devueltos por el runtime.

### `skiller status 3d7653ae-f678-4fb3-8ec9-7a945bded974`

```json
{
  "run_id": "3d7653ae-f678-4fb3-8ec9-7a945bded974",
  "status": "RUNNING",
  "wait_type": "none",
  "prompt": "",
  "last_event_sequence": 339,
  "last_event_type": "AGENT_FINAL_ASSISTANT_MESSAGE"
}
```


### `skiller logs 3d7653ae-f678-4fb3-8ec9-7a945bded974 --after 336 --limit 10`

```json
[
  {
    "sequence": 337,
    "id": "8216a08c-14f8-484a-9e1b-a650940841b4",
    "run_id": "3d7653ae-f678-4fb3-8ec9-7a945bded974",
    "type": "AGENT_TOOL_CALL",
    "created_at": "2026-12-03 12:46:46",
    "step_id": "supervisor",
    "step_type": "agent",
    "agent_sequence": 174,
    "payload": {
      "type": "tool_call",
      "turn_id": "turn-107",
      "parent_sequence": 173,
      "tool_call_id": "call_157d5ec7cc144dfcad6ad1b24d317c91",
      "tool": "shell",
      "args": {
        "command": "skiller run ./agents/alarm/alarm.yaml --detach --arg run_id=3d7653ae-f678-4fb3-8ec9-7a945bded974 --arg delay_seconds=300 --arg message=\"Supervisar serie completa Hard12: leer logs/skiller/full-series-plan.json y logs/skiller/full-series-state.json. Revisar resultados, errores y recursos. Si activo reprogramar; al terminar revisar y avanzar autom\u00e1ticamente tras limpieza/preflight. Lote 5 un intento cada vez. Objetivo 36 resultados nuevos.\"",
        "cwd": "/home/max/develop/harbor-hard12",
        "timeout": 20
      }
    }
  },
  {
    "sequence": 338,
    "id": "6f1c91bc-39cd-4b3b-ac46-61e47718b69f",
    "run_id": "3d7653ae-f678-4fb3-8ec9-7a945bded974",
    "type": "AGENT_TOOL_RESULT",
    "created_at": "2026-12-03 12:46:47",
    "step_id": "supervisor",
    "step_type": "agent",
    "agent_sequence": 175,
    "payload": {
      "type": "tool_result",
      "turn_id": "turn-107",
      "parent_sequence": 173,
      "tool_call_id": "call_157d5ec7cc144dfcad6ad1b24d317c91",
      "tool": "shell",
      "status": "COMPLETED",
      "data": {
        "ok": true,
        "exit_code": 0,
        "stdout": "{\n  \"run_id\": \"8bd7d14e-97f9-4456-bcee-4e3ef2831178\",\n  \"status\": \"CREATED\",\n  \"worker_pid\": 210392\n}\n",
        "stderr": ""
      },
      "error": null,
      "text": "{\n  \"run_id\": \"8bd7d14e-97f9-4456-bcee-4e3ef2831178\",\n  \"status\": \"CREATED\",\n  \"worker_pid\": 210392\n}"
    }
  },
  {
    "sequence": 339,
    "id": "62d119cb-fe15-49c6-a629-5c6061238f8b",
    "run_id": "3d7653ae-f678-4fb3-8ec9-7a945bded974",
    "type": "AGENT_FINAL_ASSISTANT_MESSAGE",
    "created_at": "2026-12-03 12:46:58",
    "step_id": "supervisor",
    "step_type": "agent",
    "agent_sequence": 176,
    "payload": {
      "total_tokens": 65988,
      "text": "Primer resultado del lote 2: **CSS Tree aprobado**, con **79/79 tests funcionales** y **16.715/16.715 de regresi\u00f3n**.\n\nQuedan **5 intentos activos**, sin errores registrados. Progreso global: **7/36 resultados**, con **3 aprobados**.\n\nRecursos: **46 GiB de disco libre** y **86 GiB de RAM disponible**. Pr\u00f3ximo control en **5 minutos**.",
      "usage": {
        "prompt_tokens": 65890,
        "estimated_system_tokens": 7120,
        "output_tokens": 98,
        "total_tokens": 65988,
        "cache_read_tokens": 65664,
        "cache_write_tokens": 0,
        "provider": "codex",
        "model": "gpt-6.1-sol"
      },
      "context": {
        "effective_window_tokens": 1050000,
        "max_total_tokens_ratio": 0.8,
        "window_width_tokens": null,
        "model_context_window_tokens": 1050000
      }
    }
  }
]
```


### `skiller status 8bd7d14e-97f9-4456-bcee-4e3ef2831178`

```json
{
  "run_id": "8bd7d14e-97f9-4456-bcee-4e3ef2831178",
  "status": "FAILED",
  "wait_type": "none",
  "prompt": "",
  "last_event_sequence": 4,
  "last_event_type": "RUN_FINISHED"
}
```


### `skiller logs 8bd7d14e-97f9-4456-bcee-4e3ef2831178 --limit 10`

```json
[
  {
    "sequence": 1,
    "id": "a20c3908-b189-47bd-a8ec-6c812fc52858",
    "run_id": "8bd7d14e-97f9-4456-bcee-4e3ef2831178",
    "type": "RUN_CREATE",
    "created_at": "2026-12-03 12:46:47",
    "step_id": null,
    "step_type": null,
    "agent_sequence": null,
    "payload": {
      "flow_path": "/home/max/develop/harbor-hard12/agents/alarm/alarm.yaml"
    }
  },
  {
    "sequence": 2,
    "id": "5398e13f-7c0b-4972-a084-4a64d2d772c0",
    "run_id": "8bd7d14e-97f9-4456-bcee-4e3ef2831178",
    "type": "STEP_STARTED",
    "created_at": "2026-12-03 12:46:50",
    "step_id": "schedule",
    "step_type": "shell",
    "agent_sequence": null,
    "payload": {}
  },
  {
    "sequence": 3,
    "id": "cd046ece-f21a-42af-b77b-98414289b887",
    "run_id": "8bd7d14e-97f9-4456-bcee-4e3ef2831178",
    "type": "STEP_ERROR",
    "created_at": "2026-12-03 12:47:01",
    "step_id": "schedule",
    "step_type": "shell",
    "agent_sequence": null,
    "payload": {
      "error": "database is locked"
    }
  },
  {
    "sequence": 4,
    "id": "edc17763-6f7d-41b4-8cbb-f1aea29f24f0",
    "run_id": "8bd7d14e-97f9-4456-bcee-4e3ef2831178",
    "type": "RUN_FINISHED",
    "created_at": "2026-12-03 12:47:10",
    "step_id": null,
    "step_type": null,
    "agent_sequence": null,
    "payload": {
      "status": "FAILED",
      "error": "database is locked"
    }
  }
]
```


### Resultado persistido del lote 2 (extracto)

```json
{
  "archivo": "jobs/hard12-full-20261203-132559-batch02/result.json",
  "finished_at": "2026-12-03T13:52:58.946633",
  "updated_at": "2026-12-03T13:52:58.946633",
  "n_total_trials": 6,
  "stats": {
    "n_completed_trials": 6,
    "n_errored_trials": 3,
    "n_running_trials": 0,
    "n_pending_trials": 0
  },
  "evals": {
    "skiller__deepseek-flash__hard12": {
      "reward_stats": {
        "reward": {
          "1": [
            "csstree-shorthand-expansion-comp__VZBou9e",
            "csstree-shorthand-expansion-comp__aRCF3KK",
            "csstree-shorthand-expansion-comp__CuEYJGf"
          ],
          "0.0": [
            "marimo-team__marimo-9754-noleak__JPyCnRF",
            "marimo-team__marimo-9754-noleak__K4YUsiB",
            "marimo-team__marimo-9754-noleak__ivEv4Uc"
          ]
        },
        "f2p_total": {
          "79": [
            "csstree-shorthand-expansion-comp__VZBou9e",
            "csstree-shorthand-expansion-comp__aRCF3KK",
            "csstree-shorthand-expansion-comp__CuEYJGf"
          ]
        },
        "f2p_passed": {
          "79": [
            "csstree-shorthand-expansion-comp__VZBou9e",
            "csstree-shorthand-expansion-comp__aRCF3KK",
            "csstree-shorthand-expansion-comp__CuEYJGf"
          ]
        },
        "p2p_total": {
          "16715": [
            "csstree-shorthand-expansion-comp__VZBou9e",
            "csstree-shorthand-expansion-comp__aRCF3KK",
            "csstree-shorthand-expansion-comp__CuEYJGf"
          ]
        },
        "p2p_passed": {
          "16715": [
            "csstree-shorthand-expansion-comp__VZBou9e",
            "csstree-shorthand-expansion-comp__aRCF3KK",
            "csstree-shorthand-expansion-comp__CuEYJGf"
          ]
        },
        "f2p": {
          "1.0": [
            "csstree-shorthand-expansion-comp__VZBou9e",
            "csstree-shorthand-expansion-comp__aRCF3KK",
            "csstree-shorthand-expansion-comp__CuEYJGf"
          ]
        },
        "p2p": {
          "1.0": [
            "csstree-shorthand-expansion-comp__VZBou9e",
            "csstree-shorthand-expansion-comp__aRCF3KK",
            "csstree-shorthand-expansion-comp__CuEYJGf"
          ]
        },
        "partial": {
          "1.0": [
            "csstree-shorthand-expansion-comp__VZBou9e",
            "csstree-shorthand-expansion-comp__aRCF3KK",
            "csstree-shorthand-expansion-comp__CuEYJGf"
          ]
        }
      },
      "exception_stats": {
        "AgentTimeoutError": [
          "marimo-team__marimo-9754-noleak__JPyCnRF",
          "marimo-team__marimo-9754-noleak__K4YUsiB",
          "marimo-team__marimo-9754-noleak__ivEv4Uc"
        ]
      }
    }
  }
}
```
