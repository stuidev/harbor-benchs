# Hard12 — Claude Code — Completado

- **Ejecución:** `20261204-000551`
- **Dataset:** Hard12 `v1.0.3` (versión consignada en el histórico)
- **Harbor:** `0.27.0`
- **Agente:** Claude Code `2.1.336`, nativo sin parches
- **Modelo:** `deepseek/deepseek-flash`; endpoint `https://api.deepseek.com/anthropic`
- **Configuración:** esfuerzo `high` solicitado, sin confirmación independiente del esfuerzo interno; tiempo agente ×0,25; CPU/RAM limitadas y verificadores originales; cero reintentos automáticos.
- **Plan ejecutado:** dos tareas × tres trials, máximo seis concurrentes; MASC y req_llm en tandas separadas de tres.
- **Resultados válidos:** **36/36**, 12 tareas × 3.
- **Aprobados:** **26/36 (72,2 %)**.
- **Intentos conservados:** 39: 36 válidos y 3 errores de instalación excluidos.

## Tandas y resultados

| Tarea | Resultados válidos | Aprobados | Evidencia |
|---|---:|---:|---|
| **Tanda 01 — Completada** | | | |
| `claude-code-by-agents-recursive-delegation` | 3/3 | 3/3 | [Informe](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| `termenv-preserve-ansi-resets` | 3/3 | 1/3 | [Informe](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |
| **Tanda 02 — Completada** | | | |
| `csstree-shorthand-expansion-compression` | 3/3 | 3/3 | [Informe](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| `marimo-team__marimo-9754-noleak` | 3/3 | 1/3 | [Informe](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| **Tanda 03 — Completada** | | | |
| `react-lead-form` | 3/3 | 2/3 | [Informe](tasks/react-lead-form/react-lead-form.md) |
| `instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84` | 3/3 | 2/3 | [Informe](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| **Tanda 04 — Completada** | | | |
| `happy-dom-deterministic-intersectionobserver` | 3/3 | 3/3 | [Informe](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| `helm-array-merge-strategies` | 3/3 | 3/3 | [Informe](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| **Tanda 05a — Completada** | | | |
| `jeong-sik__masc-13209` | 3/3 | 3/3 | [Informe](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| **Tanda 05b — Completada** | | | |
| `agentjido__req_llm-908` | 3/3 | 0/3 | [Informe](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |
| **Tanda 06 — Completada** | | | |
| `batched-eval-parity` | 3/3 | 2/3 | [Informe](tasks/batched-eval-parity/batched-eval-parity.md) |
| `sqlfmt-create-table-ddl-formatting` | 3/3 | 3/3 | [Informe](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |

## Tiempos y uso

Medias por resultado válido (incluyen los reemplazos; excluyen errores y diagnósticos).

| Tarea | Agente medio | Total medio |
|---|---:|---:|
| `claude-code-by-agents-recursive-delegation` | 4:21 | 6:20 |
| `termenv-preserve-ansi-resets` | 5:13 | 7:48 |
| `csstree-shorthand-expansion-compression` | 6:59 | 9:10 |
| `marimo-team__marimo-9754-noleak` | 7:48 | 12:41 |
| `react-lead-form` | 10:39 | 14:39 |
| `instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84` | 4:06 | 5:55 |
| `happy-dom-deterministic-intersectionobserver` | 10:13 | 13:12 |
| `helm-array-merge-strategies` | 12:59 | 18:45 |
| `jeong-sik__masc-13209` | 16:18 | 22:20 |
| `agentjido__req_llm-908` | 21:46 | 24:49 |
| `batched-eval-parity` | 16:24 | 23:38 |
| `sqlfmt-create-table-ddl-formatting` | 13:22 | 16:12 |

- **n_input_tokens:** 225,743,721
- **n_cache_tokens:** 223,209,728
- **n_output_tokens:** 2,450,305
- **Tokens totales (entrada + salida):** 228,194,026
- **Suma de costes registrados por Harbor:** 185.532454 USD (36/36 resultados con campo informado). No reconciliada: **no es facturación verificada de DeepSeek**.

## Incidencias y exclusiones

- Navidrome: tres fallos originales `NetworkConnectionError` durante instalación, sin recompensa; preservados en su informe. Tres reemplazos autorizados por el usuario según el histórico; 2/3 aprobados. Causa raíz no confirmada; no se modificó el instalador.
- Calentamiento `warmup-claude-code-recursive-20261203-234230` y diagnóstico `claude-code-navidrome-install-diagnostic-020853` excluidos.
- Los 36 resultados válidos no registran excepciones. Resultados negativos conservados sin seleccionar mejores recompensas.
- Incidente original (referencia histórica; archivo no disponible).
- [Histórico y registro de migración](inprogress.md).
- Informe histórico sin modificar (evidencia excluida del benchmark; conservada solo localmente).

## Trazabilidad

Migración documental: no se ejecutaron nuevos trials. `result.json`, contenido de `verifier/` y `exception.txt` cuando existe error se copiaron sin cambios desde los jobs locales. No se copiaron resúmenes de job, logs de lanzamiento ni historiales del agente. Los originales completos permanecen en `jobs/`.
