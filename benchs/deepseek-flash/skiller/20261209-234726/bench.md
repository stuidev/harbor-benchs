# Hard12 — Skiller — Completado

Ejecución: `20261209-234726`. DeepSeek Flash (`deepseek-flash`), API DeepSeek.
Skiller 0.1.0b58; adapter.skiller.agent:SkillerAgent con recuperación de usage al timeout (cambios locales sin commit).
Harbor 0.27.0; Python 3.14.4; Hard12 v1.0.3. Agente ×0.25, verificadores originales, CPU/RAM limitadas según tarea.
6 lotes de 2 tareas ×3 trials, concurrencia máxima6. Sin reintentos automáticos; pausar ante incidentes. Preservar todos los intentos; sustituciones solo autorizadas.
Ejecución histórica 20261206-125508 intacta. Diagnósticos delay-timeout y delay-success excluidos.

Resultados: **36/36**, aprobados **15/36**.

| Tarea | Completados | Aprobados | Timeouts | Evidencia |
|---|---|---|---|---|
| **Lote 01** | | |  | |
| claude-code-by-agents-recursive-delegation | 3/3 | 3/3 | 0/3 | [Informe](tasks/claude-code-by-agents-recursive-delegation/claude-code-by-agents-recursive-delegation.md) |
| termenv-preserve-ansi-resets | 3/3 | 0/3 | 0/3 | [Informe](tasks/termenv-preserve-ansi-resets/termenv-preserve-ansi-resets.md) |
| **Lote 02** | | |  | |
| csstree-shorthand-expansion-compression | 3/3 | 3/3 | 0/3 | [Informe](tasks/csstree-shorthand-expansion-compression/csstree-shorthand-expansion-compression.md) |
| marimo-team__marimo-9754-noleak | 3/3 | 0/3 | 1/3 | [Informe](tasks/marimo-team__marimo-9754-noleak/marimo-team__marimo-9754-noleak.md) |
| **Lote 03** | | |  | |
| react-lead-form | 3/3 | 1/3 | 0/3 | [Informe](tasks/react-lead-form/react-lead-form.md) |
| instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 3/3 | 1/3 | 0/3 | [Informe](tasks/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84.md) |
| **Lote 04** | | |  | |
| helm-array-merge-strategies | 3/3 | 2/3 | 0/3 | [Informe](tasks/helm-array-merge-strategies/helm-array-merge-strategies.md) |
| happy-dom-deterministic-intersectionobserver | 3/3 | 1/3 | 0/3 | [Informe](tasks/happy-dom-deterministic-intersectionobserver/happy-dom-deterministic-intersectionobserver.md) |
| **Lote 05** | | |  | |
| jeong-sik__masc-13209 | 3/3 | 0/3 | 0/3 | [Informe](tasks/jeong-sik__masc-13209/jeong-sik__masc-13209.md) |
| agentjido__req_llm-908 | 3/3 | 0/3 | 3/3 | [Informe](tasks/agentjido__req_llm-908/agentjido__req_llm-908.md) |
| **Lote 06** | | |  | |
| batched-eval-parity | 3/3 | 1/3 | 0/3 | [Informe](tasks/batched-eval-parity/batched-eval-parity.md) |
| sqlfmt-create-table-ddl-formatting | 3/3 | 3/3 | 0/3 | [Informe](tasks/sqlfmt-create-table-ddl-formatting/sqlfmt-create-table-ddl-formatting.md) |

Lote02 cerrado; pausa de revisión: Marimo0/3, un timeout750s con usage recuperado y cleanup sin procesos restantes; verificadores68passed5failed y referencias NOT_FOUND. No lanzar lote03 hasta revisar.

Usuario autoriza continuar conservando Marimo0/3, sin sustituciones. Lote03 React+Navidrome iniciado.

Pausa preventiva por aviso usuario de tokens agotados. No hay errores de cuota en los registros conservados;18 resultados terminados,restan18.

Reanudado por autorización usuario: lote04 Helm+HappyDOM.

### Incidente abierto — MASC lote05
Los tres verificadores fallaron antes de ejecutar tests por `Package conflict! Missing dependency: deps-of-masc_mcp → agent_sdk >= 0.190.10`. Rewards 0 registrados **en revisión**, no fallos funcionales demostrados. Nuevos lanzamientos pausados; req_llm continúa activo. No hay reemplazos autorizados.

### Estado tras cierre del lote 5 — Pausado
30 trials finalizados,11 aprobados registrados,usage30/30,timeouts4(Marimo1,req_llm3). Tres resultados MASC en revisión: verificador bloqueado antes de tests por dependencia `agent_sdk >= 0.190.10`;no interpretar como fallos funcionales demostrados. Req_llm0/3 con timeout1350s y cleanup sin procesos restantes. Lote06 no lanzado. Sin alarmas pendientes.

### Rectificación 2026-12-10T01:53:58.046418+01:00
MASC: revisión histórica confirma que las soluciones aprobadas actualizaron el pin canónico a v0.190.10; tarea y verificador idénticos. Se clasifica el conflicto actual como solución incompleta del modelo, no fallo externo demostrado. Se contabilizan los tres rewards0 originales, sin repetir. Usuario autoriza continuar.

## Cierre auditado

Estado: **Completado**. 36 resultados contabilizados, sin reemplazos ni reintentos.
- Aprobados/pass@1: **15/36 (41,67 %)**.
- pass@3: **8/12 (66,67 %)**.
- Tres aprobados por tarea: **3/12 (25 %)**.
- Timeouts: **4** (Marimo1, req_llm3), con usage recuperado y cleanup `remaining: []`.
- Usage de entrada, caché y salida disponible en **36/36**. Coste no registrado, no cero.
- Lote06 cerrado: Batched1/3 (5/5 tests el aprobado;1/5 los otros dos), SQLfmt3/3 (32/32 funcionales y1272/1272 regresión todos), sin excepciones.
- MASC0/3 contabilizado tras revisión: solución deja dependencia/pin incoherente; tests no ejecutados. Sin modificación del verificador ni reemplazos. Las anotaciones anteriores de pausa/en revisión quedan superadas por esta clasificación autorizada.
- Jobs originales locales preservados; evidencia seleccionada por tarea. Histórico intacto. Sin contenedores activos ni alarmas pendientes de seguimiento.
