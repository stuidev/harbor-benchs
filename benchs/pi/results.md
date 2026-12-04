# Hard12 — Pi 1.8.0

**17/36 aprobados (47,22%).** Validados12tasks x3. Calentamiento excluido.

Pi1.8.0 + deepseek-flash, high explícito, contexto1M, Harbor0.27.0, datasetv1.0.3, tiempo agente x0.25, sin reintentos.

| Tarea | Aprobados | Media agente | Media total |
|---|---:|---:|---:|
| termenv-preserve-ansi-resets | 0/3 | 418s | 517s |
| claude-code-by-agents-recursive-delegation | 3/3 | 257s | 359s |
| csstree-shorthand-expansion-compression | 2/3 | 432s | 521s |
| marimo-team__marimo-9754-noleak | 1/3 | 443s | 608s |
| react-lead-form | 0/3 | 105s | 260s |
| instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 0/3 | 244s | 382s |
| happy-dom-deterministic-intersectionobserver | 3/3 | 749s | 886s |
| helm-array-merge-strategies | 3/3 | 852s | 1145s |
| jeong-sik__masc-13209 | 2/3 | 708s | 1050s |
| agentjido__req_llm-908 | 0/3 | 1145s | 1296s |
| batched-eval-parity | 0/3 | 261s | 395s |
| sqlfmt-create-table-ddl-formatting | 3/3 | 663s | 810s |

## Incidencias
- Marimo:6fallos de instalación y1installcheck excluidos;reemplazos autorizados.Corrección NVM en adapter/pi_agent.py;originales conservados.
- MASC:1timeout1350s,verificador abortado por otra instanciaDune;reward0 conservado sin tests efectivos.
- Alarmas database is locked/estados obsoletos documentados en bug/ yprogress-pi.md.

## Tokens ycoste
{'n_input_tokens': 137122565, 'n_cache_tokens': 134683766, 'n_output_tokens': 1730882}
Coste no registrado,no equivale a cero. Entrada acumulada incluye contexto repetido;caché informada aparte.

## Comparación
Skiller19/36 (52,78%);Pi17/36 (47,22%):Pi2aprobados menos,-5,56puntos. Una serie por agente;incidencias ysustituciones documentadas, no conclusión estadística.

Detalle por intento ytiempos:logs/pi/pi-full-summary.json.

## Cronología de las tandas que cuentan

Fecha: **3 de diciembre de 2026**. Horas en **UTC**, obtenidas de started_at/finished_at con Z de los intentos seleccionados. Intervalo desde el primer intento hasta el último cierre; no incluye esperas entre tandas. Los timestamps sin zona del resumen de job aparecen una hora adelantados y no se usan aquí.

| Job | Intentos contabilizados | Inicio UTC | Fin UTC | Duración |
|---|---:|---|---|---|
| hard12-pi-20261203-181907-batch01 | 6 | 18:19:11 | 18:27:58 | 8 min 47 s |
| hard12-pi-20261203-181907-batch02 | 3 | 18:29:59 | 18:39:19 | 9 min 20 s |
| hard12-pi-20261203-181907-marimo-fixed-v2 | 3 | 19:55:55 | 20:06:46 | 10 min 50 s |
| hard12-pi-20261203-181907-batch03 | 6 | 20:08:12 | 20:15:37 | 7 min 25 s |
| hard12-pi-20261203-181907-batch04 | 6 | 20:21:35 | 20:42:34 | 20 min 58 s |
| hard12-pi-20261203-181907-batch05a | 3 | 20:45:41 | 21:12:09 | 26 min 28 s |
| hard12-pi-20261203-181907-batch05b | 3 | 21:20:23 | 21:42:54 | 22 min 30 s |
| hard12-pi-20261203-181907-batch06 | 6 | 21:45:44 | 22:00:52 | 15 min 08 s |

En batch02 cuentan únicamente los tres CSS Tree. Marimo cuenta desde marimo-fixed-v2; sus seis fallos de instalación y la validación install_only no cuentan. El calentamiento tampoco cuenta.

## Coste reconciliado con facturación DeepSeek
Export aportado por el usuario: Paid, USD, 2026-12-03, franjas19:00–23:00 UTC+1 (18:00–22:00 UTC).
- Costes horarios:0.467347884 +0.066790188 +0.661185786 +0.613076490 = **1.808400348 USD**.
- Coincide exactamente con tokens ytarifas del export de uso:134683766cachehit,2438799cachemiss,1730882salida;1700peticiones.
- Media por intento:0.050233343 USD;por aprobado:0.106376491 USD. Solo API,no infraestructura.
- Calentamiento excluido:0.032101962 USD. Serie+calentamiento:1.840502310 USD.
- Harbor no registró coste;fuente externa aportada por usuario,no consulta directa a la cuenta.

## Resumen por tarea: tiempo y coste API

Coste de los tres intentos seleccionados por tarea. Tiempo medio del agente por intento, sin preparación ni verificación. Coste calculado con tokens de Harbor y tarifas del export DeepSeek; no incluye infraestructura.

| Tarea | Aprobados | Tiempo medio del agente | Coste API (USD) |
|---|---:|---:|---:|
| Recursive Delegation | 3/3 | 4 min 17 s | 0.116215 |
| Termenv | 0/3 | 6 min 58 s | 0.159380 |
| CSS Tree | 2/3 | 7 min 12 s | 0.191753 |
| Marimo | 1/3 | 7 min 23 s | 0.117581 |
| React Lead Form | 0/3 | 1 min 45 s | 0.035117 |
| Navidrome | 0/3 | 4 min 04 s | 0.048705 |
| Helm | 3/3 | 14 min 12 s | 0.202538 |
| Happy DOM | 3/3 | 12 min 29 s | 0.182625 |
| MASC | 2/3 | 11 min 48 s | 0.141410 |
| req_llm | 0/3 | 19 min 05 s | 0.276460 |
| Batched Eval Parity | 0/3 | 4 min 21 s | 0.115478 |
| SQLfmt | 3/3 | 11 min 03 s | 0.221138 |
| **Total** | **17/36 · 47,2 %** | — | **1,808400** |

### CSV de respaldo

- [Tokens y costes por tarea](../../logs/pi/costs/task-tokens-costs.csv).
- [Tokens, costes y tiempos por intento](../../logs/pi/costs/trial-tokens-costs.csv): referencias a los resultados originales.
- [Precios por token y por millón de tokens](../../logs/pi/costs/prices.csv).
- [Consumo y facturación por hora](../../logs/pi/costs/billing-hourly.csv): transcripción de las cuatro franjas de la serie aportadas por el usuario, con zona UTC+1.

Los CSV horarios son un extracto normalizado de los datos aportados, no el export completo. No contienen identificadores de usuario ni credenciales. Los costes por tarea son una atribución calculada, no un desglose por tarea emitido por DeepSeek. Entrada total = caché hit + caché miss. La suma exacta reconciliada es **1,808400348 USD**. Calentamiento y fallos de instalación excluidos. MASC conserva el intento con timeout y verificador Dune abortado, como se documenta arriba.
