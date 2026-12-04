# Tarea ibragim-badertdinov/jeong-sik__masc-13209 — Completada

- **Ejecución:** `20261203-181907`
- **Agente:** Pi `1.8.0`
- **Modelo y proveedor:** `deepseek-flash`, DeepSeek
- **Trials previstos:** 3
- **Resultados válidos:** 3/3
- **Jobs originales:**
  - `hard12-pi-20261203-181907-batch05a`

| Trial | Estado | Recompensa | Tests funcionales | Tests regresión | Excepción | Evidencia |
|---|---|---:|---|---|---|---|
| `R9RnDDP` | Completado con excepción | 0 | 0/28 | 0/4 | AgentTimeoutError | [result.json](trials/jeong-sik__masc-13209__R9RnDDP/result.json) · [verificador](trials/jeong-sik__masc-13209__R9RnDDP/verifier/) · [excepción](trials/jeong-sik__masc-13209__R9RnDDP/exception.txt) |
| `jsgqdgr` | Completado | 1 | 28/28 | 4/4 |  | [result.json](trials/jeong-sik__masc-13209__jsgqdgr/result.json) · [verificador](trials/jeong-sik__masc-13209__jsgqdgr/verifier/) |
| `u684xEP` | Completado | 1 | 28/28 | 4/4 |  | [result.json](trials/jeong-sik__masc-13209__u684xEP/result.json) · [verificador](trials/jeong-sik__masc-13209__u684xEP/verifier/) |

## Uso

| Trial | Tiempo total | Tiempo agente | Tokens entrada | Tokens caché | Tokens salida | Tokens totales | Coste Harbor (USD) |
|---|---|---|---:|---:|---:|---:|---:|
| `R9RnDDP` | 26:28 | 22:30 | 5,296,055 | 5,217,280 | 30,105 | 5,326,160 | no informado |
| `jsgqdgr` | 12:53 | 7:28 | 4,611,596 | 4,516,096 | 30,843 | 4,642,439 | no informado |
| `u684xEP` | 13:10 | 5:26 | 4,808,581 | 4,695,040 | 30,640 | 4,839,221 | no informado |

Tiempo total = `finished_at - started_at`, redondeado al segundo. Tokens totales = entrada + salida; la caché ya está incluida en entrada. Harbor no informa coste (no equivale a cero). La atribución de facturación externa histórica se describe en [bench.md](../../bench.md); no se ha vuelto a verificar en esta migración.

**Resultado: 2/3 aprobados.**

Los nombres completos de trial se conservan en los enlaces y en los JSON. `config.job_id` conserva el UUID original del job; `id` conserva el UUID del trial. Las rutas `trial_uri` corresponden al equipo original y no se han reescrito.

**Advertencia MASC:** R9RnDDP alcanzó el límite de agente (1350 s), con AgentTimeoutError y recompensa 0 marcada válida por Harbor. El verificador abortó por otra instancia Dune sin ejecutar tests efectivos; los contadores 0/28 y 0/4 son valores reportados, no evidencia de tests ejecutados. Se mantiene en el cómputo histórico y no se reemplaza.
