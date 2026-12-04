# Tarea ibragim-badertdinov/happy-dom-deterministic-intersectionobserver — Completada

- **Ejecución:** `20261203-181907`
- **Agente:** Pi `1.8.0`
- **Modelo y proveedor:** `deepseek-flash`, DeepSeek
- **Trials previstos:** 3
- **Resultados válidos:** 3/3
- **Jobs originales:**
  - `hard12-pi-20261203-181907-batch04`

| Trial | Estado | Recompensa | Tests funcionales | Tests regresión | Excepción | Evidencia |
|---|---|---:|---|---|---|---|
| `57Sxm66` | Completado | 1 | 14/14 | 9/9 |  | [result.json](trials/happy-dom-deterministic-intersec__57Sxm66/result.json) · [verificador](trials/happy-dom-deterministic-intersec__57Sxm66/verifier/) |
| `KgWEPs7` | Completado | 1 | 14/14 | 9/9 |  | [result.json](trials/happy-dom-deterministic-intersec__KgWEPs7/result.json) · [verificador](trials/happy-dom-deterministic-intersec__KgWEPs7/verifier/) |
| `dPDCLr8` | Completado | 1 | 14/14 | 9/9 |  | [result.json](trials/happy-dom-deterministic-intersec__dPDCLr8/result.json) · [verificador](trials/happy-dom-deterministic-intersec__dPDCLr8/verifier/) |

## Uso

| Trial | Tiempo total | Tiempo agente | Tokens entrada | Tokens caché | Tokens salida | Tokens totales | Coste Harbor (USD) |
|---|---|---|---:|---:|---:|---:|---:|
| `57Sxm66` | 13:14 | 10:56 | 3,386,270 | 3,309,184 | 59,283 | 3,445,553 | no informado |
| `KgWEPs7` | 15:57 | 14:02 | 3,874,258 | 3,810,176 | 51,459 | 3,925,717 | no informado |
| `dPDCLr8` | 15:06 | 12:27 | 5,933,479 | 5,843,200 | 70,958 | 6,004,437 | no informado |

Tiempo total = `finished_at - started_at`, redondeado al segundo. Tokens totales = entrada + salida; la caché ya está incluida en entrada. Harbor no informa coste (no equivale a cero). La atribución de facturación externa histórica se describe en [bench.md](../../bench.md); no se ha vuelto a verificar en esta migración.

**Resultado: 3/3 aprobados.**

Los nombres completos de trial se conservan en los enlaces y en los JSON. `config.job_id` conserva el UUID original del job; `id` conserva el UUID del trial. Las rutas `trial_uri` corresponden al equipo original y no se han reescrito.
