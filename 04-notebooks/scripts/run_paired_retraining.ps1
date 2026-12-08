# Reentrenamiento pareado Nerfacto vs. Splatfacto (revision de diciembre 2026).
# Mismas imagenes, misma resolucion y mismo conjunto de evaluacion para las dos tecnicas en cada
# edificio; tres semillas por configuracion. Datasets: build_paired_datasets.py.
#
# Por cada (sitio, metodo, semilla): ns-train y despues ns-eval sobre el split de evaluacion
# (guarda eval.json y los renders). Es reanudable: saltea lo que ya tiene eval.json.
# Cada comando docker que se ejecuta queda escrito en comandos.log.
#
#   powershell -File run_paired_retraining.ps1                      # las 18 corridas
#   powershell -File run_paired_retraining.ps1 -Iter 300 -Salida prueba -Sitios templete -Semillas 42
param(
    [int]$Iter = 30000,
    [string[]]$Sitios = @("paraguas", "templete", "panteon"),
    [string[]]$Metodos = @("nerfacto", "splatfacto"),
    [int[]]$Semillas = @(42, 43, 44),
    [string]$Salida = "outputs",
    [string]$Raiz = "C:\nerfstudio_work\reentrenamiento-pareado",
    [string]$Imagen = "ghcr.io/nerfstudio-project/nerfstudio:latest"
)
$ErrorActionPreference = "Continue"
$out = Join-Path $Raiz $Salida
New-Item -ItemType Directory -Force $out | Out-Null
$cmdLog = Join-Path $out "comandos.log"
$estado = Join-Path $out "estado.log"

function Anotar($t) { "$(Get-Date -Format s)  $t" | Tee-Object -FilePath $estado -Append }

function Correr($nombre, $log, $argsDocker) {
    "$(Get-Date -Format s)  docker $($argsDocker -join ' ')" | Add-Content $cmdLog
    & docker @argsDocker *> $log
    return $LASTEXITCODE
}

# Parametros de Nerfacto iguales en los tres edificios (los del Panteon DJI original, que eran los
# que entraban en 6 GB de VRAM): 4096 rayos, 32 imagenes en cache que se renuevan cada 100 pasos.
$nerfacto = @(
    "--pipeline.datamanager.train-num-rays-per-batch", "4096",
    "--pipeline.datamanager.train-num-images-to-sample-from", "32",
    "--pipeline.datamanager.train-num-times-to-repeat-images", "100",
    "--pipeline.datamanager.eval-num-images-to-sample-from", "4",
    "--pipeline.datamanager.eval-num-times-to-repeat-images", "100",
    "--pipeline.datamanager.max-thread-workers", "1"
)

Anotar "INICIO iter=$Iter sitios=$($Sitios -join ',') metodos=$($Metodos -join ',') semillas=$($Semillas -join ',')"
foreach ($semilla in $Semillas) {
    foreach ($sitio in $Sitios) {
        foreach ($metodo in $Metodos) {
            $exp = "$sitio-pareado"
            $ts = "seed$semilla"
            $dirHost = Join-Path $out "$exp\$metodo\$ts"
            $dirCont = "/outputs/$exp/$metodo/$ts"
            if (Test-Path (Join-Path $dirHost "eval.json")) { Anotar "SALTEA $sitio $metodo $ts (ya evaluado)"; continue }
            # Si el entrenamiento ya llego al ultimo paso y solo fallo la evaluacion, no se reentrena.
            $ckptFinal = Join-Path $dirHost ("nerfstudio_models\step-{0:d9}.ckpt" -f ($Iter - 1))
            $entrenado = (Test-Path $ckptFinal) -and (Test-Path (Join-Path $dirHost "config.yml"))
            if ((Test-Path $dirHost) -and -not $entrenado) { Remove-Item -Recurse -Force $dirHost }   # corrida incompleta: se rehace entera
            New-Item -ItemType Directory -Force (Join-Path $out "logs") | Out-Null
            New-Item -ItemType Directory -Force (Join-Path $Raiz "cache-torch") | Out-Null
            # TORCH_HOME persistente: los pesos de AlexNet (LPIPS) se bajan una sola vez. Sin esto cada
            # ns-eval los vuelve a bajar y una descarga corrupta hace fallar la evaluacion.
            $base = @("run", "--rm", "--gpus", "all", "--cpus=4", "--memory=7g", "--shm-size=2g",
                "-e", "TORCH_HOME=/cache", "-v", "$Raiz\cache-torch:/cache",
                "-v", "$Raiz\datasets\${sitio}:/data:ro", "-v", "${out}:/outputs", $Imagen)
            $extra = @()
            if ($metodo -eq "nerfacto") { $extra = $nerfacto }
            $train = $base + @("ns-train", $metodo, "--data", "/data", "--output-dir", "/outputs",
                "--experiment-name", $exp, "--timestamp", $ts, "--max-num-iterations", "$Iter",
                "--machine.seed", "$semilla", "--vis", "tensorboard", "--steps-per-save", "5000",
                "--steps-per-eval-all-images", "1000000") + $extra +
                @("nerfstudio-data", "--downscale-factor", "1", "--train-split-fraction", "0.9")
            $min = $null
            if (-not $entrenado) {
                Anotar "TRAIN  $sitio $metodo $ts"
                $t0 = Get-Date
                $rc = Correr "train" (Join-Path $out "logs\$sitio-$metodo-$ts-train.log") $train
                $min = [math]::Round(((Get-Date) - $t0).TotalMinutes, 1)
                if ($rc -ne 0 -or -not (Test-Path (Join-Path $dirHost "config.yml"))) { Anotar "FALLO  train $sitio $metodo $ts (rc=$rc, $min min)"; continue }
            }
            Anotar "EVAL   $sitio $metodo $ts (train $min min)"
            $eval = $base + @("ns-eval", "--load-config", "$dirCont/config.yml", "--output-path", "$dirCont/eval.json",
                "--render-output-path", "$dirCont/eval-renders")
            # Hasta 3 intentos: con poca memoria libre docker a veces no logra arrancar el contenedor (rc=125).
            foreach ($intento in 1..3) {
                $rc = Correr "eval" (Join-Path $out "logs\$sitio-$metodo-$ts-eval.log") $eval
                if (Test-Path (Join-Path $dirHost "eval.json")) { break }
                Anotar "REINT  eval $sitio $metodo $ts (rc=$rc, intento $intento)"
                Start-Sleep -Seconds 90
            }
            if ($rc -ne 0 -or -not (Test-Path (Join-Path $dirHost "eval.json"))) { Anotar "FALLO  eval $sitio $metodo $ts (rc=$rc)"; continue }
            @{ sitio = $sitio; metodo = $metodo; semilla = $semilla; iteraciones = $Iter; minutos_train = $min } |
                ConvertTo-Json | Set-Content (Join-Path $dirHost "corrida.json")
            Anotar "OK     $sitio $metodo $ts"
        }
    }
}
Anotar "FIN"
