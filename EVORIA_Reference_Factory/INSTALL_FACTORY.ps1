param([switch]$Complements)

$ErrorActionPreference = 'Stop'
$factoryRoot = $PSScriptRoot
$factoryPython = Join-Path $factoryRoot '.venv\Scripts\python.exe'
$comfyRoot = Join-Path $factoryRoot 'ComfyUI'
$comfyRevision = 'a277b5bf213e8a44fa34817b7770b54f86ef4cea'

function Invoke-Checked([string]$Executable, [string[]]$CommandArgs) {
    & $Executable @CommandArgs
    if ($LASTEXITCODE -ne 0) {
        throw "$Executable a renvoyé le code $LASTEXITCODE."
    }
}

Get-Command git,uv,curl.exe | Out-Null
foreach ($directory in @('Cache','Database','Library','Benchmarks','Exports','Rejected','Logs','Models')) {
    [void][IO.Directory]::CreateDirectory((Join-Path $factoryRoot $directory))
}

if (!(Test-Path -LiteralPath (Join-Path $comfyRoot 'main.py'))) {
    Invoke-Checked git @('clone','--depth','1','--branch','v0.46.0',
        'https://github.com/Comfy-Org/ComfyUI.git',$comfyRoot)
}
$installed = Invoke-Checked git @('-C',$comfyRoot,'rev-parse','HEAD')
if ($installed -ne $comfyRevision) {
    throw 'La version ComfyUI installée diffère de celle validée pour la Factory.'
}

$env:UV_PYTHON_INSTALL_DIR = Join-Path $factoryRoot 'Python'
$env:UV_CACHE_DIR = Join-Path $factoryRoot 'Cache\uv'
Invoke-Checked uv @('python','install','3.13.18','--no-bin')
Invoke-Checked uv @('venv','--allow-existing','--managed-python','--python','3.13.18',
    (Join-Path $factoryRoot '.venv'))
Invoke-Checked uv @('pip','install','--python',$factoryPython,'torch==2.12.1','torchvision==0.27.1',
    '--index-url','https://download.pytorch.org/whl/cu130')
Invoke-Checked uv @('pip','install','--python',$factoryPython,
    '-r',(Join-Path $comfyRoot 'requirements.txt'),
    'fastapi==0.165.0','uvicorn==0.55.0','ImageHash==4.3.2','opencv-python-headless==5.1.0.95')
Invoke-Checked uv @('pip','check','--python',$factoryPython)

$download = Join-Path $factoryRoot 'Scripts\weights.py'
if ($Complements) {
    Invoke-Checked $factoryPython @('-X','utf8',$download)
} else {
    foreach ($weight in @('z_image_turbo_nvfp4.safetensors','qwen_3_4b_fp8_mixed.safetensors','vae/ae.safetensors')) {
        Invoke-Checked $factoryPython @('-X','utf8',$download,'--only',$weight)
    }
}

$factory = Join-Path $factoryRoot 'App\factory.py'
Invoke-Checked $factoryPython @('-X','utf8',$factory,'plan-night')
Write-Host 'Installation terminée. Ouvrir START_FACTORY.bat.'
