# Resultado final Hard12 — serie20261203-132559

Configuración: Harbor0.27.0, Skiller0.1.0b56, deepseek-flash, Hard12v1.0.3 local; multiplicador agente0.25. No se verificó snapshot del proveedor independientemente del identificador configurado.

## Resultado

- 36/36 resultados registrados,12 tareas con3 intentos cada una; 19/36 aprobados (52.8%).
- Al menos un aprobado: 8/12 tareas.
- Costes y tokens: no registrados por el adaptador; no equivalen a cero.

| Tarea | Aprobados | Excepciones | Duración media total/intento |
|---|---:|---|---:|
| termenv-preserve-ansi-resets | 0/3 | {} | 8.8min |
| agentjido__req_llm-908 | 0/3 | {'AgentTimeoutError': 3} | 25.9min |
| batched-eval-parity | 3/3 | {} | 14.3min |
| claude-code-by-agents-recursive-delegation | 2/3 | {} | 7.6min |
| csstree-shorthand-expansion-compression | 3/3 | {} | 10.9min |
| happy-dom-deterministic-intersectionobserver | 1/3 | {'AgentTimeoutError': 1} | 22.9min |
| helm-array-merge-strategies | 2/3 | {'AgentTimeoutError': 1} | 26.9min |
| instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 3/3 | {} | 12.6min |
| jeong-sik__masc-13209 | 2/3 | {'AgentTimeoutError': 1} | 17.6min |
| marimo-team__marimo-9754-noleak | 0/3 | {'AgentTimeoutError': 3} | 16.6min |
| react-lead-form | 0/3 | {} | 13.5min |
| sqlfmt-create-table-ddl-formatting | 3/3 | {} | 21.3min |

## Incidencias y cambios de protocolo

- Nueve AgentTimeoutError incluidos en las recompensas: Marimo3, Helm1, HappyDOM1, MASC1, req_llm3.
- MASC2 tiene recompensa0 tras timeout, pero su verificador abortó por otra instancia Dune. No representa tests ejecutados y fallidos. Los36 son resultados persistidos, no36 verificaciones funcionales completas.
- MASC1 original falló compilación por enlaces rotos. Se conserva excluido en `hard12-full-20261203-132559-batch05-masc-01`; fue sustituido por la repetición aprobada por instrucción expresa del usuario. Hay37 ejecuciones de serie conservadas para36 resultados seleccionados, excluyendo calentamiento.
- El usuario cambió lote5 de secuencial a req_llm3 concurrentes más MASC3. Mantener esta desviación al comparar.
- Supervisor anterior quedó sin progreso; alarma database is locked. Se recuperó con nuevo supervisor. Otras alarmas notificaron pero conservaron CREATED: evidencia preservada en bug/ antes de retirar registros obsoletos.
- Uso elevado de swap observado durante MASC2 con límite8GiB; desapareció al cerrar entorno. No se confirmó relación causal con timeout.
- No hubo selección de mejores intentos fuera de la sustitución solicitada; resultados negativos y artefactos conservados.

## Comparación orientativa

Benchmark Almanac consultado2026-12-03: DeepSeekV4.1Flash1017+OpenCode63.9%, frente a nuestro52.8% (19/36), diferencia4 éxitos/11.1puntos. No comparación controlada: harness, snapshot y límites exactos no equiparados; incidencias y sustitución deben declararse. Fuente:https://www.benchmarkalmanac.com/benchmarks/hard12/

## Artefactos y cierre

- Detalle verificable por intento: logs/skiller/full-series-summary.json,36 rutas result_path, recompensas, excepciones y tiempos.
- Histórico completo: progress.md. Dataset, wheel, parches, logs y resultados conservados.
- Lote6 duró25min25s y aprobó6/6 sin excepciones. SQLfmt32/32 funcionales y1272/1272 regresión en cada intento.
- Alarma final c6de16fa-d1e9-4e91-af5f-a44ed20135da SUCCEEDED; sin nueva alarma programada. Ningún contenedor activo al cierre; disco49GiB libre y RAM89GiB disponible.
