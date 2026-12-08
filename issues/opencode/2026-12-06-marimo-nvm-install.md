# OpenCode: instalación NVM falla en Marimo

Job hard12-opencode-20261206-154006-batch02;trials cL2eiQL,FQ85pey,VDFKrGS. NonZeroAgentExitCodeError,sin recompensa ni ejecución de agente. Instalador instala NVM en /workspace/.config/nvm y luego source /root/.nvm/nvm.sh inexistente. Tres errores de setup,no reward0. Evidencia en benchs/opencode/20261206-154006/tasks/marimo-team__marimo-9754-noleak/trials/. Pausar nuevos lanzamientos,seguir React activo. No correcciones/reemplazos sin autorización.

Usuario autoriza adaptador local. Creado adapter/opencode_agent.py siguiendo Pi:exportNVM_DIR ymkdir. Pruebas identidad/reenvío async ypreparación real del directorio aprobadas por ejecución directa(pytestausente). Diagnóstico install_onlyen curso antes replacements,excluido. No se parchea Harbor ni dataset.

Validación real install_only aprobada,sin excepción,agent_info1.19.6. Job hard12-opencode-20261206-154006-marimo-installcheck excluido;3reemplazos autorizados lanzados en hard12-opencode-20261206-154006-marimo-nvmfix.

Reemplazos qStEZt2,sa6Vvcj,EgNuoCt superan instalación pero opencode run devuelve UnknownError/Unexpected server error (refs err_6dbe05b6,err_d50db0c5,err_3b62170f). Sin recompensa ni verificación. Logs nativos locales disponibles en jobs/job/trial/agent/opencode/xdg-data/opencode/log/opencode.log,no líneas error detectadas en revisión inicial. No atribuir aún al proveedor ni NVM. Preservados originales yselección result/exception;no repetir automáticamente.

2026-12-06T16:51:54.403665+00:00 — Causa confirmada DEBUG:ProviderModelNotFoundError. Harbor escribe provider/model en HOME/.config/opencode/opencode.json pero imagen tiene XDG_CONFIG_HOME=/workspace/.config;OpenCode lee otra ruta. Adaptador ahora exportaXDG_CONFIG_HOME=HOME/.config ademásNVM.2pruebas aprobadas;opencode models reconoce deepseek-flash ysmoke API respondeOK(exit0) con credencial reenviada comoOPENAI_API_KEY igualHarbor. Un primer smoke manual401 por reenviar nombre equivocado,corregido sin cambiar credencial;no es fallo proveedor. Diagnósticos excluidos. Usuario autorizó verificar/resolver;3nuevosreemplazos hard12-opencode-20261206-154006-marimo-xdgfix PID1507019,misma configuración,sin seleccionar recompensas.

Error adicional del operador:config install_onlypersistida porHarbor fija verifier.disable=true. Al convertir a ejecución completa se cambió install_only=false sin restablecer verifier.disable=false. MarimoXDGfix ejecutó agentes pero no verificadores. Originales preservados,no contar como resultados ni repetir sin autorización.

2026-12-06T17:10:45.727614+00:00 Usuario autoriza repetir3Marimo. Job hard12-opencode-20261206-154006-marimo-verified;verificador explícitamente habilitado yvalidado en config resuelta antes lanzamiento.
