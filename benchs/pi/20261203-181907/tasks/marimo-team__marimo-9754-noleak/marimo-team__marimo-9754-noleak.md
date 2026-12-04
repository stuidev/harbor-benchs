# Tarea ibragim-badertdinov/marimo-team__marimo-9754-noleak — Completada

- **Ejecución:** `20261203-181907`
- **Agente:** Pi `1.8.0`
- **Modelo y proveedor:** `deepseek-flash`, DeepSeek
- **Trials previstos:** 3
- **Resultados válidos:** 3/3
- **Jobs originales:**
  - `hard12-pi-20261203-181907-batch02`
  - `hard12-pi-20261203-181907-marimo-fixed-v2`
  - `hard12-pi-20261203-181907-marimo-install-check`
  - `hard12-pi-20261203-181907-marimo-nvmfix-204626`

| Trial | Estado | Recompensa | Tests funcionales | Tests regresión | Excepción | Evidencia |
|---|---|---:|---|---|---|---|
| `bSY9jQy` | Error de instalación; excluido | no disponible | no informado | no informado | NonZeroAgentExitCodeError | [result.json](trials/marimo-team__marimo-9754-noleak__bSY9jQy/result.json) · [excepción](trials/marimo-team__marimo-9754-noleak__bSY9jQy/exception.txt) |
| `pBT62AF` | Error de instalación; excluido | no disponible | no informado | no informado | NonZeroAgentExitCodeError | [result.json](trials/marimo-team__marimo-9754-noleak__pBT62AF/result.json) · [excepción](trials/marimo-team__marimo-9754-noleak__pBT62AF/exception.txt) |
| `uvAacCa` | Error de instalación; excluido | no disponible | no informado | no informado | NonZeroAgentExitCodeError | [result.json](trials/marimo-team__marimo-9754-noleak__uvAacCa/result.json) · [excepción](trials/marimo-team__marimo-9754-noleak__uvAacCa/exception.txt) |
| `ZLUWuJG` | Completado; reemplazo autorizado | 0.0 | no informado | no informado |  | [result.json](trials/marimo-team__marimo-9754-noleak__ZLUWuJG/result.json) · [verificador](trials/marimo-team__marimo-9754-noleak__ZLUWuJG/verifier/) |
| `eaWGWhP` | Completado; reemplazo autorizado | 1.0 | no informado | no informado |  | [result.json](trials/marimo-team__marimo-9754-noleak__eaWGWhP/result.json) · [verificador](trials/marimo-team__marimo-9754-noleak__eaWGWhP/verifier/) |
| `mAsn8he` | Completado; reemplazo autorizado | 0.0 | no informado | no informado |  | [result.json](trials/marimo-team__marimo-9754-noleak__mAsn8he/result.json) · [verificador](trials/marimo-team__marimo-9754-noleak__mAsn8he/verifier/) |
| `PpUY2HV` | Diagnóstico install_only; excluido | no disponible | no informado | no informado |  | [result.json](trials/marimo-team__marimo-9754-noleak__PpUY2HV/result.json) |
| `4A37ndN` | Error de instalación; excluido | no disponible | no informado | no informado | NonZeroAgentExitCodeError | [result.json](trials/marimo-team__marimo-9754-noleak__4A37ndN/result.json) · [excepción](trials/marimo-team__marimo-9754-noleak__4A37ndN/exception.txt) |
| `kwMxazH` | Error de instalación; excluido | no disponible | no informado | no informado | NonZeroAgentExitCodeError | [result.json](trials/marimo-team__marimo-9754-noleak__kwMxazH/result.json) · [excepción](trials/marimo-team__marimo-9754-noleak__kwMxazH/exception.txt) |
| `zuYRmto` | Error de instalación; excluido | no disponible | no informado | no informado | NonZeroAgentExitCodeError | [result.json](trials/marimo-team__marimo-9754-noleak__zuYRmto/result.json) · [excepción](trials/marimo-team__marimo-9754-noleak__zuYRmto/exception.txt) |

## Uso

| Trial | Tiempo total | Tiempo agente | Tokens entrada | Tokens caché | Tokens salida | Tokens totales | Coste Harbor (USD) |
|---|---|---|---:|---:|---:|---:|---:|
| `bSY9jQy` | 2:13 | no informado | no informado | no informado | no informado | no informado | no informado |
| `pBT62AF` | 2:11 | no informado | no informado | no informado | no informado | no informado | no informado |
| `uvAacCa` | 2:11 | no informado | no informado | no informado | no informado | no informado | no informado |
| `ZLUWuJG` | 10:51 | 8:21 | 2,222,429 | 2,145,403 | 29,381 | 2,251,810 | no informado |
| `eaWGWhP` | 10:43 | 8:13 | 2,462,225 | 2,384,123 | 27,461 | 2,489,686 | no informado |
| `mAsn8he` | 8:50 | 5:36 | 4,031,983 | 3,937,152 | 34,303 | 4,066,286 | no informado |
| `PpUY2HV` | 2:19 | no informado | no informado | no informado | no informado | no informado | no informado |
| `4A37ndN` | 1:30 | no informado | no informado | no informado | no informado | no informado | no informado |
| `kwMxazH` | 1:29 | no informado | no informado | no informado | no informado | no informado | no informado |
| `zuYRmto` | 1:29 | no informado | no informado | no informado | no informado | no informado | no informado |

Tiempo total = `finished_at - started_at`, redondeado al segundo. Tokens totales = entrada + salida; la caché ya está incluida en entrada. Harbor no informa coste (no equivale a cero). La atribución de facturación externa histórica se describe en [bench.md](../../bench.md); no se ha vuelto a verificar en esta migración.

**Resultado: 1/3 aprobados.**

Los nombres completos de trial se conservan en los enlaces y en los JSON. `config.job_id` conserva el UUID original del job; `id` conserva el UUID del trial. Las rutas `trial_uri` corresponden al equipo original y no se han reescrito.

Seis fallos de instalación sin recompensa excluidos (tres originales y tres tras una primera corrección insuficiente). Corrección NVM y repetición autorizadas el 2026-12-03T19:46:26.635344+00:00 según el histórico. El diagnóstico install_only se muestra, pero no cuenta entre los 36 resultados. Los tres resultados de marimo-fixed-v2 son los reemplazos contabilizados.

[Incidente Marimo](../../../../../issues/pi/2026-12-03-pi-marimo-nvm-path.md).
