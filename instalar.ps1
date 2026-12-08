param([ValidateSet("projeto", "global")][string]$Escopo = "projeto", [string]$Raiz, [switch]$WhisperX, [switch]$SemDependencias)
$ErrorActionPreference = "Stop"
$argsInstall = @((Join-Path $PSScriptRoot "instalar.py"), "--escopo", $Escopo)
if ($Raiz) { $argsInstall += @("--raiz", $Raiz) }
if ($WhisperX) { $argsInstall += "--whisperx" }
if ($SemDependencias) { $argsInstall += "--sem-dependencias" }
if (Get-Command py -ErrorAction SilentlyContinue) { & py -3 @argsInstall }
elseif (Get-Command python -ErrorAction SilentlyContinue) { & python @argsInstall }
else { throw "Instale Python 3.10+ e adicione ao PATH." }
exit $LASTEXITCODE
