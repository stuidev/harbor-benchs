# Hard12 — Pi — Completado

- **Ejecución:** `20261203-181907`
- **Dataset:** Hard12 `v1.0.3` (versión consignada en el histórico)
- **Harbor:** `0.27.0`
- **Agente:** Pi `1.8.0`, integración nativa inicial; adaptador local NVM desde los reemplazos de Marimo
- **Modelo:** `deepseek/deepseek-flash`; endpoint `https://api.deepseek.com`
- **Configuración:** esfuerzo `high` explícito, contexto 1.000.000; según configuración original; tiempo agente ×0,25; CPU/RAM limitadas y verificadores originales; cero reintentos automáticos.
- **Plan ejecutado:** dos tareas × tres trials, máximo seis concurrentes; MASC y req_llm en tandas separadas de tres.
- **Resultados válidos:** **36/36**, 12 tareas × 3.
- **Aprobados:** **17/36 (47,2 %)**.
- **Intentos conservados:** 43: 36 válidos, 6 errores de instalación y 1 diagnóstico de instalación excluidos.

## Tandas y resultados

| Tarea | Resultados válidos | Aprobados | Evidencia |
|---|---:|---:|---|
| **Tanda 01 — Completada** | | | |
| `claude-code-by-agents-recursive-delegation` | 3/3 | 3/3 | [Informe](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| `termenv-preserve-ansi-resets` | 3/3 | 0/3 | [Informe](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |
| **Tanda 02 — Completada** | | | |
| `csstree-shorthand-expansion-compression` | 3/3 | 2/3 | [Informe](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| `marimo-team__marimo-9754-noleak` | 3/3 | 1/3 | [Informe](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| **Tanda 03 — Completada** | | | |
| `react-lead-form` | 3/3 | 0/3 | [Informe](tasks/react-lead-form/react-lead-form.md) |
| `instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84` | 3/3 | 0/3 | [Informe](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| **Tanda 04 — Completada** | | | |
| `happy-dom-deterministic-intersectionobserver` | 3/3 | 3/3 | [Informe](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| `helm-array-merge-strategies` | 3/3 | 3/3 | [Informe](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| **Tanda 05a — Completada** | | | |
| `jeong-sik__masc-13209` | 3/3 | 2/3 | [Informe](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| **Tanda 05b — Completada** | | | |
| `agentjido__req_llm-908` | 3/3 | 0/3 | [Informe](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |
| **Tanda 06 — Completada** | | | |
| `batched-eval-parity` | 3/3 | 0/3 | [Informe](tasks/batched-eval-parity/batched-eval-parity.md) |
| `sqlfmt-create-table-ddl-formatting` | 3/3 | 3/3 | [Informe](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |

## Tiempos y uso

Medias por resultado válido (incluyen los reemplazos; excluyen errores y diagnósticos).

| Tarea | Agente medio | Total medio |
|---|---:|---:|
| `claude-code-by-agents-recursive-delegation` | 4:17 | 5:59 |
| `termenv-preserve-ansi-resets` | 6:58 | 8:37 |
| `csstree-shorthand-expansion-compression` | 7:12 | 8:41 |
| `marimo-team__marimo-9754-noleak` | 7:23 | 10:08 |
| `react-lead-form` | 1:45 | 4:20 |
| `instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84` | 4:04 | 6:22 |
| `happy-dom-deterministic-intersectionobserver` | 12:29 | 14:46 |
| `helm-array-merge-strategies` | 14:12 | 19:05 |
| `jeong-sik__masc-13209` | 11:48 | 17:30 |
| `agentjido__req_llm-908` | 19:05 | 21:36 |
| `batched-eval-parity` | 4:21 | 6:35 |
| `sqlfmt-create-table-ddl-formatting` | 11:03 | 13:30 |

- **n_input_tokens:** 137,122,565
- **n_cache_tokens:** 134,683,766
- **n_output_tokens:** 1,730,882
- **Tokens totales (entrada + salida):** 138,853,447
- **Coste Harbor:** no informado en los 36 resultados; no equivale a cero.

## Facturación histórica

El informe histórico atribuye **1,808400348 USD** de API a esta serie, a partir de un export aportado por el usuario (1700 peticiones), y **0,032101962 USD** al calentamiento excluido. Los CSV y el export citados no están disponibles en esta copia del repositorio. Se conserva esa atribución histórica, pero no se presenta como reconciliación verificada durante esta migración ni se reconstruyen precios ausentes.

## Incidencias y exclusiones

- Marimo: seis errores de instalación NVM sin recompensa y un diagnóstico install_only excluidos del cómputo y preservados en su informe. Tres resultados finales de marimo-fixed-v2 contabilizados, 1/3 aprobado.
- La integración cambió: corrección local export NVM_DIR y mkdir antes de instalar; la primera corrección falló y la segunda fue validada. No fue una serie con integración invariable.
- MASC: un AgentTimeoutError a 1350 s y recompensa 0 válida según Harbor; verificador Dune abortado sin tests efectivos. Se conserva entre los 36 resultados, con advertencia expresa en el informe de tarea.
- Calentamiento warmup-pi-recursive-20261203-174955 excluido.
- Incidentes de alarmas database is locked y estados obsoletos consignados en el histórico; no se vuelven a verificar retrospectivamente.
- Incidente Marimo (referencia histórica; archivo no disponible).
- [Histórico y registro de migración](inprogress.md).
- Informe histórico sin modificar (evidencia excluida del benchmark; conservada solo localmente).

## Trazabilidad

Migración documental: no se ejecutaron nuevos trials. `result.json`, contenido de `verifier/` y `exception.txt` cuando existe error se copiaron sin cambios desde los jobs locales. No se copiaron resúmenes de job, logs de lanzamiento ni historiales del agente. Los originales completos permanecen en `jobs/`.
