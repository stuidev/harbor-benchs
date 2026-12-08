# Hard12 — OpenCode — Completado

Ejecución: **20261206-154006**. Resultado: **23/36 aprobados (63,9 %)**; 12 tareas con tres recompensas válidas cada una. Una recompensa 0 de MASC corresponde a verificación bloqueada, no a tests ejecutados.

## Configuración
OpenCode **1.19.6**, Harbor **0.27.0**, Hard12 **v1.0.3**, modelo deepseek/deepseek-flash, endpoint https://api.deepseek.com. Agente ×0,25; CPU/RAM y verificadores originales, sin overrides; cero reintentos automáticos. Hasta nueve trials concurrentes, sin solapar lotes. Credencial por variable de entorno, sin guardar secretos.

Integración nativa inicial; adaptador local adapter.opencode_agent:OpenCodeAgent desde los reemplazos de Marimo y en lotes 3–4. Alinea NVM y XDG_CONFIG_HOME. Cambio documentado y autorizado. Effort no especificado por OpenCode; DeepSeek documenta high por defecto. Sin captura HTTP para verificar cada petición. Calentamiento excluido (evidencia excluida del benchmark; conservada solo localmente).

## Resultados

| Lote | Tarea | Completados | Aprobados | Evidencia |
|---|---|---|---|---|
| 1 | claude-code-by-agents-recursive-delegation | 3/3 | 3/3 | [Informe](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| 1 | termenv-preserve-ansi-resets | 3/3 | 0/3 | [Informe](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |
| 1 | csstree-shorthand-expansion-compression | 3/3 | 3/3 | [Informe](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| 2 | react-lead-form | 3/3 | 3/3 | [Informe](tasks/react-lead-form/react-lead-form.md) |
| 2 | instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 3/3 | 1/3 | [Informe](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| 2 | marimo-team__marimo-9754-noleak | 3/3 | 1/3 | [Informe](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| 3 | helm-array-merge-strategies | 3/3 | 3/3 | [Informe](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| 3 | happy-dom-deterministic-intersectionobserver | 3/3 | 3/3 | [Informe](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| 3 | sqlfmt-create-table-ddl-formatting | 3/3 | 2/3 | [Informe](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |
| 4 | jeong-sik__masc-13209 | 3/3 | 2/3 | [Informe](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| 4 | agentjido__req_llm-908 | 3/3 | 0/3 | [Informe](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |
| 4 | batched-eval-parity | 3/3 | 2/3 | [Informe](tasks/batched-eval-parity/batched-eval-parity.md) |

## Lotes
| Lote | Resultados | Aprobados |
|---|---:|---:|
| 1 | 9/9 | 6/9 |
| 2 | 9/9 | 5/9 |
| 3 | 9/9 | 8/9 |
| 4 | 9/9 | 4/9 |

## Incidencias y reemplazos
- Marimo: tres errores de instalación NVM, tres errores de arranque por desalineación XDG y tres ejecuciones sin verificador por error del operador. No cuentan como recompensas ni como fallos del agente. Originales preservados, reemplazos autorizados; los tres intentos finales verificados dieron 1/3. Diagnósticos separados y excluidos. [Incidente NVM](../../../../issues/opencode/2026-12-06-marimo-nvm-install.md).
- MASC: un timeout dejó Dune activo; el verificador abortó antes de ejecutar tests. Harbor registró reward 0 válido: conservado con advertencia, sin sustitución. Los otros dos intentos aprobaron 28/28 funcionales y 4/4 de regresión.
- Batched: tres excepciones de salida NonZeroAgentExitCodeError; EPIPE confirmado en los primeros dos. Los tres se verificaron: 5/5, 1/5 y 5/5 tests. Recompensas 1,0,1 conservadas, sin sustituciones.
- req_llm: un timeout; los tres ejecutaron tests y recibieron reward 0.

## Cierre
Ventana de resultados contabilizados: 2026-12-06 15:40:15.203074+00:00 — 2026-12-06 18:15:21.640918+00:00; duración 2:35:06.437844, incluye pausas y diagnóstico, no representa tiempo puro de agente.

Uso agregado de los 36 resultados seleccionados (excluye calentamiento, diagnósticos e intentos descartados): cobertura 36/36 con entrada disponible.

| Métrica | Valor registrado |
|---|---:|
| n_input_tokens | 178226704 |
| n_cache_tokens | 175714304 |
| n_output_tokens | 617583 |
| cost_usd | 2.194138512 |

Entrada incluye caché; no sumarlas. Coste registrado por Harbor, no facturación reconciliada ni gasto total de toda la investigación.

Sin contenedores activos al cierre. Informe y evidencia sin publicar en Git. Véase [seguimiento y decisiones](inprogress.md).

Alarma final 44844a3e-b85e-4114-bd91-c27493b0d152 entregada y eliminada; sin alarmas pendientes de esta ejecución.
