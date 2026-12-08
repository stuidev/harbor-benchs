# batched-eval-parity — Completado

Job: hard12-opencode-20261206-154006-batch04. 3/3 resultados, 2 aprobados. OpenCode1.19.6/adaptadorlocalNVM+XDG;deepseek/deepseek-flash, límites originales.

| Trial | Reward | Funcionales | Regresión | Excepción | Evidencia |
|---|---:|---|---|---|---|
| batched-eval-parity__3HkfTUA | 0.0 | 1/5 | —/— | NonZeroAgentExitCodeError | [Resultado](trials/batched-eval-parity__3HkfTUA/result.json) · [Verificador](trials/batched-eval-parity__3HkfTUA/verifier) · [Excepción](trials/batched-eval-parity__3HkfTUA/exception.txt) |
| batched-eval-parity__BdzvVGt | 1.0 | 5/5 | —/— | NonZeroAgentExitCodeError | [Resultado](trials/batched-eval-parity__BdzvVGt/result.json) · [Verificador](trials/batched-eval-parity__BdzvVGt/verifier) · [Excepción](trials/batched-eval-parity__BdzvVGt/exception.txt) |

## Uso
Entrada incluye caché; coste registrado,no facturación.

| Trial | Entrada | Caché | Salida | USD |
|---|---:|---:|---:|---:|
| batched-eval-parity__3HkfTUA | 10269742 | 10193152 | 27243 | 0.12113775599999999 |
| batched-eval-parity__BdzvVGt | 6546060 | 6486784 | 23088 | 0.09589555200000002 |

Incidencias: Batched BdzvVGt y 3HkfTUA tienen EPIPE de salida; tests efectivos 5/5 y1/5 respectivamente. MASC WzBTEe2 timeout y verificador abortado por Dune activo: cero registrado,no tests ejecutados. Sin repeticiones.

## Último intento

| Trial | Reward | Tests | Evidencia |
|---|---:|---|---|
| batched-eval-parity__VKKS5cr | 1 | 5/5 | [Resultado](trials/batched-eval-parity__VKKS5cr/result.json) · [Verificador](trials/batched-eval-parity__VKKS5cr/verifier) · [Excepción](trials/batched-eval-parity__VKKS5cr/exception.txt) |

Excepción NonZeroAgentExitCodeError; el verificador terminó y aprobó.

| Trial | Entrada | Caché incluida | Salida | USD registrado |
|---|---:|---:|---:|---:|
| batched-eval-parity__VKKS5cr | 10864421 | 10797056 | 36045 | 0.12158071800000002 |
