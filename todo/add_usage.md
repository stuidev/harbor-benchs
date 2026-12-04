# Pendiente: reportar usage de Skiller a Harbor

## Estado

Pendiente de que `--wait` añada señalización de secuencias. No implementar todavía: el contrato exacto de los campos y límites debe verificarse cuando esté disponible.

## Objetivo

Rellenar `AgentContext` en `adapter/skiller_agent.py` con el consumo de cada intento. Actualmente estos campos no se reportan; valores vacíos no significan consumo cero.

En las tareas actuales, Harbor llama a `run()` una vez por intento. Dentro de ese método Skiller realiza múltiples llamadas al modelo y herramientas. Deben agregarse todas las llamadas del intento, no solo el último mensaje ni toda la tanda.

## Flujo previsto

1. Obtener de `input receive ... --wait` el rango de secuencias que delimita la tarea.
2. Recuperar sus eventos con `skiller logs RUN_ID --after CURSOR --limit N`, paginando y respetando el límite superior. Comprobar si cada extremo es inclusivo o exclusivo.
3. Extraer un usage por respuesta real del proveedor. Evitar duplicados de streaming, mensajes, resultados y relecturas. Verificar si los valores son por llamada o acumulados. Incluir subagentes si existen y definir cómo recuperar sus eventos.
4. Sumar y asignar al `context` recibido por `SkillerAgent.run()`:

   | Usage Skiller | AgentContext Harbor |
   |---|---|
   | `prompt_tokens` | `n_input_tokens`: entrada total, incluida caché |
   | `cache_read_tokens` | `n_cache_tokens`: subconjunto de entrada |
   | `output_tokens` | `n_output_tokens` |

5. Guardar evidencia en `agent/usage.json`: run ID, rango, eventos contabilizados, totales y advertencias de cobertura incompleta. Sin credenciales.
6. Al finalizar `run()`, Harbor recoge ese contexto y lo persiste en `agent_result` del `result.json` del intento y en los agregados del job. No hace falta enviar otra petición a Harbor.

## Casos especiales

- Timeouts, errores y cancelación: no depender solo del final normal de `run()`. Evaluar recogida en `finally` y probar si puede completarse durante la cancelación, sin ocultar el error original. Alternativa: estudiar `populate_context_post_run(context)`, hook usado por Pi para leer logs sincronizados al host.
- Datos ausentes: conservar `None`, no convertir desconocidos en cero; señalar agregados incompletos.
- No sumar razonamiento otra vez si ya está incluido en salida.
- Excluir preparación y ejecuciones ajenas al rango, documentando el alcance.
- El agregado debe ser idempotente ante relecturas.

## Coste

Inicialmente dejar `cost_usd=None`. Si después se calcula con tarifas, registrar moneda, fuente, vigencia y fórmula. Distinguir coste calculado de facturación externa confirmada. Los informes del proveedor pueden llegar con retraso: no atribuir consumo solo por franjas horarias.

## Validación

- Inspeccionar eventos reales y el nuevo contrato de secuencias de la versión elegida.
- Añadir tests de paginación, límites de rango, duplicados, ausencias y cancelación.
- Ejecutar calentamiento y contrastar eventos, `usage.json`, `agent_result` y agregado del job.
- Reconciliar tokens con un export consolidado del proveedor; coincidencia de totales no prueba atribución temporal por petición.

## Referencias

- `adapter/skiller_agent.py`: `SkillerAgent.run()` recibe `AgentContext`.
- Harbor 0.27.0: `harbor.models.agent.context.AgentContext`.
- Harbor 0.27.0: `harbor.agents.installed.pi.Pi.populate_context_post_run()` como ejemplo desde logs.
- En el wheel Skiller b56 se verificó que los eventos de mensajes incluyen usage con `prompt_tokens`, `cache_read_tokens` y `output_tokens`. Falta validar el JSON real y la futura delimitación antes de implementar.
