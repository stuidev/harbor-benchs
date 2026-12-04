# Tarea ibragim-badertdinov/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 — Completada

- **Ejecución:** `20261203-181907`
- **Agente:** Pi `1.8.0`
- **Modelo y proveedor:** `deepseek-flash`, DeepSeek
- **Trials previstos:** 3
- **Resultados válidos:** 3/3
- **Jobs originales:**
  - `hard12-pi-20261203-181907-batch03`

| Trial | Estado | Recompensa | Tests funcionales | Tests regresión | Excepción | Evidencia |
|---|---|---:|---|---|---|---|
| `85kagUX` | Completado | 0.0 | no informado | no informado |  | [result.json](trials/instance_navidrome__navidrome-69__85kagUX/result.json) · [verificador](trials/instance_navidrome__navidrome-69__85kagUX/verifier/) |
| `jEgbewA` | Completado | 0.0 | no informado | no informado |  | [result.json](trials/instance_navidrome__navidrome-69__jEgbewA/result.json) · [verificador](trials/instance_navidrome__navidrome-69__jEgbewA/verifier/) |
| `xN7zjnS` | Completado | 0.0 | no informado | no informado |  | [result.json](trials/instance_navidrome__navidrome-69__xN7zjnS/result.json) · [verificador](trials/instance_navidrome__navidrome-69__xN7zjnS/verifier/) |

## Uso

| Trial | Tiempo total | Tiempo agente | Tokens entrada | Tokens caché | Tokens salida | Tokens totales | Coste Harbor (USD) |
|---|---|---|---:|---:|---:|---:|---:|
| `85kagUX` | 7:25 | 5:05 | 650,402 | 620,928 | 16,053 | 666,455 | no informado |
| `jEgbewA` | 5:33 | 3:18 | 701,247 | 665,344 | 15,733 | 716,980 | no informado |
| `xN7zjnS` | 6:09 | 3:50 | 830,036 | 802,176 | 15,637 | 845,673 | no informado |

Tiempo total = `finished_at - started_at`, redondeado al segundo. Tokens totales = entrada + salida; la caché ya está incluida en entrada. Harbor no informa coste (no equivale a cero). La atribución de facturación externa histórica se describe en [bench.md](../../bench.md); no se ha vuelto a verificar en esta migración.

**Resultado: 0/3 aprobados.**

Los nombres completos de trial se conservan en los enlaces y en los JSON. `config.job_id` conserva el UUID original del job; `id` conserva el UUID del trial. Las rutas `trial_uri` corresponden al equipo original y no se han reescrito.

El histórico documenta que TestArtwork sí se ejecutó: 20 specs, 19 aprobadas y una fallida por tipo PNG. El mensaje Missing tests del resumen no debe interpretarse como ausencia de ejecución.
