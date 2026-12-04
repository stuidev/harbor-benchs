# Hard12 — Claude Code + DeepSeek Flash

Serie `20261204-000551`. **26/36 aprobados (72,2 %)**. 12 tareas × 3 intentos; calentamiento excluido.

## Configuración
Harbor 0.27.0; Claude Code 2.1.336 nativo, sin parches; `deepseek/deepseek-flash` mediante endpoint Anthropic de DeepSeek; esfuerzo high solicitado, sin confirmación independiente del esfuerzo interno del proveedor. Dataset Hard12 v1.0.3 local; tiempo agente ×0,25; CPU/RAM y verificadores según tarea; cero reintentos automáticos.

## Resultados y tiempos
Tiempos medios por intento, min:seg. Total incluye preparación y verificación.

| Tarea | Aprobados | Agente medio | Total medio |
|---|---:|---:|---:|
| claude-code-by-agents-recursive-delegation | 3/3 | 4:21 | 6:20 |
| termenv-preserve-ansi-resets | 1/3 | 5:13 | 7:48 |
| marimo-team__marimo-9754-noleak | 1/3 | 7:48 | 12:41 |
| csstree-shorthand-expansion-compression | 3/3 | 6:59 | 9:10 |
| react-lead-form | 2/3 | 10:39 | 14:39 |
| instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 2/3 | 4:06 | 5:55 |
| happy-dom-deterministic-intersectionobserver | 3/3 | 10:13 | 13:12 |
| helm-array-merge-strategies | 3/3 | 12:59 | 18:45 |
| jeong-sik__masc-13209 | 3/3 | 16:18 | 22:20 |
| agentjido__req_llm-908 | 0/3 | 21:46 | 24:49 |
| sqlfmt-create-table-ddl-formatting | 3/3 | 13:22 | 16:12 |
| batched-eval-parity | 2/3 | 16:24 | 23:38 |

## Tokens y coste
- n_input_tokens: 225,743,721
- n_cache_tokens: 223,209,728
- n_output_tokens: 2,450,305
- El coste registrado por Harbor NO está reconciliado y no debe interpretarse como facturación DeepSeek. Falta export consolidado de toda la serie.

## Incidencias y selección
- Tres instalaciones originales de Navidrome fallaron al conectar con downloads.claude.ai (curl 7). Sin tarea ni verificador. Se conservan y excluyen del cómputo; usuario autorizó tres reemplazos.
- Instalación nativa validada sin cambios; causa raíz original no confirmada. Comprobación install_only excluida. Reemplazos Navidrome: 2/3.
- Los 36 intentos seleccionados tienen recompensa y ninguna excepción registrada. Resultados negativos conservados sin seleccionar mejores repeticiones.
- MASC 3/3: verificadores ejecutados, 28/28 funcionales y 4/4 regresión por intento.

## Comparación
| Harness | Aprobados | Score |
|---|---:|---:|
| Claude Code | 26/36 | 72,2 % |
| Skiller | 19/36 | 52,8 % |
| Pi | 17/36 | 47,2 % |

Comparación de estas ejecuciones, no evidencia estadística concluyente. Diferencias de integración y sustituciones/incidencias de series previas deben considerarse.

## Evidencias
- [Resumen individual y tokens](../../logs/claude-code/full-summary.json)
- [Plan](../../logs/claude-code/full-plan.json)
- [Estado](../../logs/claude-code/full-state.json)
- [Histórico y lanzamientos](../../benchs/claude-code/progress.md)
- [Incidente Navidrome](../../issues/claude-code/2026-12-04-claude-code-navidrome-install-network.md)
- Resultados originales: rutas `result_path` del resumen, conservados en `jobs/`.
