# Hard12 — Skiller — Completado con incidencias

Ejecución: 20261206-125508

Skiller 0.1.0b58; adapter.skiller_agent:SkillerAgent; deepseek-flash, DeepSeek https://api.deepseek.com; Harbor 0.27.0; Python 3.14.4; Hard12 v1.0.3. Perfil/proveedor/harness del repositorio (HEAD ac052f5ff24a50088bb1b72e2b312ebef8acf48a). Agente ×0.25, verificadores e instrucciones originales; CPU/RAM limitadas sin overrides; cero reintentos automáticos.

Plan: 12 tareas ×3 trials independientes =36; hasta6 simultáneos. Esperar todos los verificadores antes del siguiente lote. MASC y req_llm juntos en lote05 (cambio autorizado durante lote03). Pausar ante incidentes; reemplazos solo autorizados, sin selección retrospectiva. Calentamiento excluido: informe (evidencia excluida del benchmark; conservada solo localmente). Cambio histórico: b56 → b58, adaptador actual recoge uso; concurrencia/grupos según Pi/Claude Code.

Resultados: 36/36 recompensas válidas según Harbor; aprobados 19/36 (52,8 %). Dos ceros MASC con verificador abortado, no tests efectivos.

| Tarea | Completados | Aprobados | Evidencia |
|---|---|---|---|
| **Lote 01** | | | |
| claude-code-by-agents-recursive-delegation | 3/3 | 3/3 | [Informe](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| termenv-preserve-ansi-resets | 3/3 | 0/3 | [Informe](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |
| **Lote 02** | | | |
| csstree-shorthand-expansion-compression | 3/3 | 1/3 | [Informe](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| marimo-team__marimo-9754-noleak | 3/3 | 0/3 | [Informe](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| **Lote 03** | | | |
| react-lead-form | 3/3 | 2/3 | [Informe](tasks/react-lead-form/react-lead-form.md) |
| instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 3/3 | 3/3 | [Informe](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| **Lote 04** | | | |
| helm-array-merge-strategies | 3/3 | 3/3 | [Informe](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| happy-dom-deterministic-intersectionobserver | 3/3 | 2/3 | [Informe](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| **Lote 05a** | | | |
| jeong-sik__masc-13209 | 3/3 | 1/3 | [Informe](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| **Lote 05b** | | | |
| agentjido__req_llm-908 | 3/3 | 0/3 | [Informe](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |
| **Lote 06** | | | |
| batched-eval-parity | 3/3 | 1/3 | [Informe](tasks/batched-eval-parity/batched-eval-parity.md) |
| sqlfmt-create-table-ddl-formatting | 3/3 | 3/3 | [Informe](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |

Lote01 cerrado:6/6 resultados,3aprobados;Recursive3/3,Termenv0/3. Sin excepciones ni reintentos. Tokens entrada17.130.321 (caché16.879.616 incluida),salida317.309;coste no disponible.

Lote02 cerrado:6/6 resultados válidos,1aprobado. Marimo0/3, un AgentTimeoutError a750s. Pausa de revisión antes de lote03; sin sustituciones.

Revisión de lote02 cerrada: sin evidencia de fallo setup; timeout previsto y resultados negativos conservados. Lote03 iniciado.

Cambio autorizado: lote05A MASC×3 y05B req_llm×3 se ejecutarán juntos, concurrencia6, tras cierre04 y preflight de recursos.

Lote03 cerrado6/6,5aprobados;React2/3,Navidrome3/3,sin excepciones ni reintentos.

Lote04 cerrado6/6válidos,5aprobados;Helm3/3,HappyDOM2/3.Sin excepciones/reintentos.

Incidencia05: MASC3ok3Cw8 timeout1350s yverificador abortado por Dune activo;reward0 válido registrado,pero sin tests efectivos. ÚltimoMASC en verificación;no lanzar06 hasta revisar.

Lote05 cerrado:6/6recompensas válidas segúnHarbor,1aprobado;dos verificaciones MASC abortadas por Dune activo. Incidente pendiente de decisión antes06.

Usuario autoriza continuar tras revisión Dune: se conservan resultados originales sin sustituciones ni cambios de setup. Incidente: [informe](../../../../issues/skiller/2026-12-06-masc-dune-after-timeout.md). Lote06 iniciado: Batched×3+SQLfmt×3,concurrencia6.

## Cierre verificado

Lote06:6/6resultados,4aprobados;Batched1/3,SQLfmt3/3. SQLfmtgRQ7ACr timeout1350s pero verificación completa aprobada. Sin repeticiones ni cambios de configuración.

Tiempo desde primer trial hasta último: 2:21:28.968253. Excepciones registradas:7(AgentTimeoutError).

Uso agregado disponible (no implica cobertura completa):

| Contador | Tokens | Trials con contador |
|---|---:|---:|
| n_input_tokens | 141952924 | 29/36 |
| n_cache_tokens | 140401536 | 29/36 |
| n_output_tokens | 1955672 | 29/36 |

Entrada incluye caché; no sumarla de nuevo. Coste no disponible,no cero. Dos MASC no ejecutaron tests por Dune activo;reward0 conservado según política Harbor y autorización de continuar,sin sustituciones. Ver [incidente](../../../../issues/skiller/2026-12-06-masc-dune-after-timeout.md). Calentamiento excluido. Sin publicación Git.
