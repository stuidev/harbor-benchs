# Alarma

Flow sin modelo: espera una demora y entrega una notificación a un run de Skiller.

Parámetros obligatorios:
- `run_id`: UUID del run receptor.
- `delay_seconds`: demora en segundos, mayor o igual a cero.
- `message`: instrucción para el receptor, por ejemplo revisar una tanda de Harbor.

Ejecutar desde el mismo entorno y configuración de Runtime que el receptor:

```bash
skiller run ./agents/alarm/alarm.yaml --detach \
  --arg run_id=UUID_DEL_RECEPTOR \
  --arg delay_seconds=300 \
  --arg message="Revisar el progreso de la tanda de Harbor"
```

La llamada devuelve el identificador del run de la alarma. El receptor debe quedar esperando entrada antes del disparo. Se envía `[Notification][Alarma]` seguido de un JSON con `message`; el receptor debe procesarlo como una petición de revisión.

La entrega solo se considera correcta si el CLI termina correctamente y responde `accepted: true`. Ante un rechazo, reintenta hasta tres veces, separadas por cinco segundos. Una respuesta inválida, un error de ejecución o el agotamiento de los intentos hace fallar el flow; consultar sus logs y estado. No garantiza entrega si el receptor continúa ocupado.

Usa el Python del Runtime y hereda su configuración, incluida `SKILLER_DB_PATH` si está definida. No se debe ejecutar dentro del sandbox de una tarea: debe poder acceder al mismo Runtime que supervisa las tandas. La demora ocupa un proceso; no es un temporizador persistente y no sobrevive al reinicio del servidor. No repite evaluaciones ni decide cuándo lanzar otra tanda.
