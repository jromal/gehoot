@echo off
setlocal EnableExtensions

:: ==========================================================
:: CONFIG: Source Selection
:: ==========================================================
:: "local"  = run Python scripts from this CMD file's folder (default)
:: "remote" = download one authenticated SharePoint Python file, then run it
set "SOURCE_MODE=local"

:: ==========================================================
:: CONFIG: Local Mode (Primary / Default)
:: ==========================================================
:: Leave SCRIPT_TO_RUN empty for automatic local selection:
:: - 0 Python files: install/update uv only, then stop
:: - 1 Python file: select it automatically; press P to enter arguments
:: - Multiple files: show a numbered menu; use P1, P2, etc. for arguments
::
:: To always run one local file, enter its filename:
:: set "SCRIPT_TO_RUN=my_script.py"
set "SCRIPT_TO_RUN="

:: Optional arguments always passed to the local script.
:: Additional arguments can still be requested with P or Pn.
set "SCRIPT_ARGS="

:: ==========================================================
:: CONFIG: General Settings
:: ==========================================================
:: UPDATE_MODE:
:: "update"   = attempt silent uv update (default)
:: "download" = force a fresh uv ZIP installation
set "UPDATE_MODE=update"

:: PAUSE_MODE: "always", "on_error", or "never"
set "PAUSE_MODE=on_error"

:: Corporate proxy / Zscaler settings
set "UV_SYSTEM_CERTS=true"
set "UV_INSECURE_HOST=astral.sh,github.com,objects.githubusercontent.com,raw.githubusercontent.com,pypi.org,files.pythonhosted.org"
set "INSTALL_DIR=%USERPROFILE%\.local\bin"

:: ==========================================================
:: CONFIG: Remote SharePoint Mode (Secondary / Advanced)
:: ==========================================================
:: These settings are used only when SOURCE_MODE=remote.
:: In CMD files, encoded percent signs must be doubled: use %%20, not %20.
set "SHAREPOINT_URL="
set "REMOTE_FILENAME="

:: Optional arguments passed to the downloaded remote script.
set "REMOTE_ARGS="

:: Seconds allowed for Edge sign-in, page loading, and download.
set "DOWNLOAD_TIMEOUT_SECONDS=180"

:: yes = delete the downloaded script after execution; no = keep it.
set "DELETE_REMOTE_AFTER_RUN=yes"

:: ==========================================================
:: INTERNAL SETTINGS - normally do not change
:: ==========================================================
set "DOWNLOAD_FOLDER=%TEMP%\python_remote"
set "EDGE_PROFILE=%LOCALAPPDATA%\PythonRemote\EdgeProfile"
set "PS_FILE=%TEMP%\python_remote_%RANDOM%_%RANDOM%.ps1"
set "DOWNLOADED_SCRIPT=%DOWNLOAD_FOLDER%\%REMOTE_FILENAME%"
set "UV_REDUCED_NOTE=Only download and installation/update of uv was done."
set "REMOTE_ACTIVE="
set "RC=0"

pushd "%~dp0"

set "TASK_DESC=Updating/Running - auto-detect local .py"
if /i "%SOURCE_MODE%"=="remote" set "TASK_DESC=Download/Run remote %REMOTE_FILENAME%"
if /i "%SOURCE_MODE%"=="local" if not "%SCRIPT_TO_RUN%"=="" set "TASK_DESC=Updating/Running %SCRIPT_TO_RUN%"

echo ==========================================================
echo START: %DATE% %TIME%
echo MODE:  %SOURCE_MODE%
echo TASK:  %TASK_DESC%
echo ==========================================================
echo.

:: ----------------------------------------------------------
:: 1) Determine if uv must be installed or updated
:: ----------------------------------------------------------
where uv >nul 2>&1
if errorlevel 1 (
    echo [WARN] uv not found. Initializing installation...
    goto :DOWNLOAD_INSTALL
)
if /i "%UPDATE_MODE%"=="download" (
    echo [INFO] UPDATE_MODE is 'download'. Forcing fresh ZIP install...
    goto :DOWNLOAD_INSTALL
)
goto :SELF_UPDATE

:: ----------------------------------------------------------
:: 2) ZIP installation logic
:: ----------------------------------------------------------
:DOWNLOAD_INSTALL
if exist "%TEMP%\uv_install.zip" del /q "%TEMP%\uv_install.zip" >nul 2>&1
if exist "%TEMP%\uv_extract" rmdir /s /q "%TEMP%\uv_extract" >nul 2>&1

echo [INFO] Downloading uv (Method: curl)...
curl.exe -k -L -# -f -o "%TEMP%\uv_install.zip" "https://github.com/astral-sh/uv/releases/latest/download/uv-x86_64-pc-windows-msvc.zip"
if not exist "%TEMP%\uv_install.zip" (
    echo [INFO] curl failed. Retrying with PowerShell WebClient...
    powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference='Stop'; [Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12; [System.Net.ServicePointManager]::ServerCertificateValidationCallback={$true}; $wc=New-Object Net.WebClient; $wc.Proxy=[Net.WebRequest]::GetSystemWebProxy(); $wc.Proxy.Credentials=[Net.CredentialCache]::DefaultCredentials; $wc.DownloadFile('https://github.com/astral-sh/uv/releases/latest/download/uv-x86_64-pc-windows-msvc.zip', $env:TEMP + '\uv_install.zip')"
)
if not exist "%TEMP%\uv_install.zip" (
    echo [ERROR] Failed to download uv via proxy.
    set "RC=1"
    goto :END_LOGIC
)

echo [INFO] Extracting binaries...
mkdir "%TEMP%\uv_extract" >nul 2>&1
tar.exe -xf "%TEMP%\uv_install.zip" -C "%TEMP%\uv_extract"
if errorlevel 1 (
    echo [ERROR] Failed to extract uv.
    set "RC=1"
    goto :END_LOGIC
)

echo [INFO] Installing to %INSTALL_DIR%...
if not exist "%INSTALL_DIR%" mkdir "%INSTALL_DIR%"
for /r "%TEMP%\uv_extract" %%F in (uv.exe uvx.exe uvw.exe) do copy /y "%%F" "%INSTALL_DIR%\" >nul
set "PATH=%INSTALL_DIR%;%PATH%"
del /q "%TEMP%\uv_install.zip" >nul 2>&1
rmdir /s /q "%TEMP%\uv_extract" >nul 2>&1
echo [OK] Installation complete.
goto :PREPARE_SOURCE

:: ----------------------------------------------------------
:: 3) uv self update
:: ----------------------------------------------------------
:SELF_UPDATE
echo [INFO] Checking for updates in background...
uv self update >nul 2>&1
goto :PREPARE_SOURCE

:: ----------------------------------------------------------
:: 4) Select local or remote source
:: ----------------------------------------------------------
:PREPARE_SOURCE
if /i "%SOURCE_MODE%"=="local" goto :PREPARE_LOCAL
if /i "%SOURCE_MODE%"=="remote" goto :PREPARE_REMOTE

echo [ERROR] SOURCE_MODE must be "local" or "remote".
set "RC=1"
goto :END_LOGIC

:: ----------------------------------------------------------
:: 4A) Local source - original default behavior
:: ----------------------------------------------------------
:PREPARE_LOCAL
set "SELECT_CANCELLED="
set "NO_SCRIPTS_FOUND="
set "INFO_PAUSE="
set "PARAM_REQUESTED=0"
set "USER_ARGS="
call :SELECT_SCRIPT_IF_EMPTY

if defined SELECT_CANCELLED (
    echo [INFO] Cancelled by user. Exiting normally.
    set "RC=0"
    goto :END_LOGIC
)
if defined NO_SCRIPTS_FOUND (
    echo [INFO] No Python .py scripts found in this folder.
    echo [INFO] %UV_REDUCED_NOTE%
    echo [INFO] Nothing to run - exiting normally.
    set "RC=0"
    set "INFO_PAUSE=1"
    goto :END_LOGIC
)
if errorlevel 1 (
    set "RC=1"
    goto :END_LOGIC
)
if not exist "%SCRIPT_TO_RUN%" (
    echo [ERROR] Script not found: "%SCRIPT_TO_RUN%"
    set "RC=1"
    goto :END_LOGIC
)
if "%PARAM_REQUESTED%"=="1" (
    echo.
    set /p USER_ARGS=Enter arguments. Press Enter for none: 
    echo.
)
set "RUNTIME_ARGS=%SCRIPT_ARGS%"
if defined USER_ARGS set "RUNTIME_ARGS=%SCRIPT_ARGS% %USER_ARGS%"
goto :RUN_APP

:: ----------------------------------------------------------
:: 4B) Remote SharePoint source
:: ----------------------------------------------------------
:PREPARE_REMOTE
set "REMOTE_ACTIVE=1"
if not defined SHAREPOINT_URL (
    echo [ERROR] SOURCE_MODE is remote, but SHAREPOINT_URL is empty.
    set "RC=1"
    goto :END_LOGIC
)
if not defined REMOTE_FILENAME (
    echo [ERROR] SOURCE_MODE is remote, but REMOTE_FILENAME is empty.
    set "RC=1"
    goto :END_LOGIC
)

if not exist "%DOWNLOAD_FOLDER%" mkdir "%DOWNLOAD_FOLDER%"
del /q "%DOWNLOAD_FOLDER%\*" >nul 2>&1
if exist "%DOWNLOADED_SCRIPT%" (
    echo [ERROR] The previous downloaded script could not be removed.
    set "RC=1"
    goto :END_LOGIC
)

powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "$lines=[IO.File]::ReadAllLines('%~f0'); $mark=[Array]::IndexOf($lines,'# POWERSHELL_PAYLOAD'); if($mark -lt 0){exit 1}; [IO.File]::WriteAllLines('%PS_FILE%', $lines[($mark+1)..($lines.Length-1)], [Text.UTF8Encoding]::new($false))"
if errorlevel 1 (
    echo [ERROR] Could not prepare the embedded SharePoint downloader.
    set "RC=1"
    goto :END_LOGIC
)

powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%PS_FILE%" -Url "%SHAREPOINT_URL%" -ExpectedName "%REMOTE_FILENAME%" -DownloadFolder "%DOWNLOAD_FOLDER%" -Profile "%EDGE_PROFILE%" -TimeoutSeconds %DOWNLOAD_TIMEOUT_SECONDS%
set "RC=%ERRORLEVEL%"
del /q "%PS_FILE%" >nul 2>&1
if not "%RC%"=="0" goto :END_LOGIC

if not exist "%DOWNLOADED_SCRIPT%" (
    echo [ERROR] Download reported success, but the script was not found.
    set "RC=1"
    goto :END_LOGIC
)

set "VALIDATE_SCRIPT=%DOWNLOADED_SCRIPT%"
powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "$p=$env:VALIDATE_SCRIPT; $b=[IO.File]::ReadAllBytes($p); if($b.Length -eq 0){exit 2}; $n=[Math]::Min($b.Length,4096); $t=[Text.Encoding]::UTF8.GetString($b,0,$n); if($t -match '(?is)^\s*<!doctype\s+html|^\s*<html\b|Sign in to your account'){exit 3}; exit 0"
if errorlevel 3 (
    echo [ERROR] SharePoint returned HTML or a sign-in page instead of Python.
    set "RC=1"
    goto :END_LOGIC
)
if errorlevel 2 (
    echo [ERROR] The downloaded Python script is empty.
    set "RC=1"
    goto :END_LOGIC
)

set "SCRIPT_TO_RUN=%DOWNLOADED_SCRIPT%"
set "RUNTIME_ARGS=%REMOTE_ARGS%"
goto :RUN_APP

:: ----------------------------------------------------------
:: 5) Run selected/downloaded application
:: ----------------------------------------------------------
:RUN_APP
echo [INFO] Environment ready.
echo.
set "UV_NO_SELF_UPDATE=1"
echo [RUN] uv run "%SCRIPT_TO_RUN%" %RUNTIME_ARGS%
uv run "%SCRIPT_TO_RUN%" %RUNTIME_ARGS%
set "RC=%ERRORLEVEL%"
echo.
echo [DONE] Exit code: %RC%
goto :END_LOGIC

:: ----------------------------------------------------------
:: Local script selection logic
:: ----------------------------------------------------------
:SELECT_SCRIPT_IF_EMPTY
if not "%SCRIPT_TO_RUN%"=="" exit /b 0
setlocal EnableDelayedExpansion
set "FILE_COUNT=0"
for %%F in (*.py) do (
    set /a FILE_COUNT+=1
    set "FILE_!FILE_COUNT!=%%F"
)
if "!FILE_COUNT!"=="0" (
    endlocal & set "NO_SCRIPTS_FOUND=1"
    exit /b 0
)
if "!FILE_COUNT!"=="1" (
    set "CHOSEN=!FILE_1!"
    set "WANT_PARAMS=0"
    echo [INFO] SCRIPT_TO_RUN is empty. Found one Python file: "!CHOSEN!"
    echo [INFO] Press P within 2 seconds to enter parameters, or wait to run normally.
    powershell.exe -NoProfile -Command "$end=(Get-Date).AddSeconds(2); while((Get-Date) -lt $end){ if([Console]::KeyAvailable){ $c=[Console]::ReadKey($true).KeyChar; if($c -eq 'P' -or $c -eq 'p'){ exit 1 } else { exit 0 } } Start-Sleep -Milliseconds 50 } exit 0"
    if errorlevel 1 set "WANT_PARAMS=1"
    for %%A in ("!CHOSEN!") do for %%B in ("!WANT_PARAMS!") do endlocal & set "SCRIPT_TO_RUN=%%~A" & set "PARAM_REQUESTED=%%~B"
    exit /b 0
)

echo [INFO] SCRIPT_TO_RUN is empty. Found !FILE_COUNT! Python files in: "%CD%"
echo.
for /l %%I in (1,1,!FILE_COUNT!) do echo   %%I^) !FILE_%%I!
echo   0^) Cancel
echo.
echo [INFO] Enter 1..!FILE_COUNT! to run normally.
echo [INFO] Enter P1..P!FILE_COUNT! to enter parameters and run.
echo.

:SELECT_PROMPT
set "USER_CHOICE="
set /p USER_CHOICE=Select: 
if not defined USER_CHOICE (
    echo [WARN] Please enter 0, 1..!FILE_COUNT!, or P1..P!FILE_COUNT!.
    goto :SELECT_PROMPT
)
if "%USER_CHOICE%"=="0" (
    endlocal & set "SELECT_CANCELLED=1"
    exit /b 0
)
set "PARAM_MODE=0"
set "NUM_PART=%USER_CHOICE%"
if /i "%USER_CHOICE:~0,1%"=="P" (
    set "PARAM_MODE=1"
    set "NUM_PART=%USER_CHOICE:~1%"
)
echo(!NUM_PART!| findstr /r "^[0-9][0-9]*$" >nul
if errorlevel 1 (
    echo [WARN] Invalid input. Use 0, 1..!FILE_COUNT!, or P1..P!FILE_COUNT!.
    goto :SELECT_PROMPT
)
set /a N=!NUM_PART! 2>nul
if !N! LSS 1 (
    echo [WARN] Please enter 0, 1..!FILE_COUNT!, or P1..P!FILE_COUNT!.
    goto :SELECT_PROMPT
)
if !N! GTR !FILE_COUNT! (
    echo [WARN] Please enter 0, 1..!FILE_COUNT!, or P1..P!FILE_COUNT!.
    goto :SELECT_PROMPT
)
set "CHOSEN=!FILE_%N%!"
if "!PARAM_MODE!"=="1" (
    echo [INFO] Selected: "!CHOSEN!" - parameters requested
) else (
    echo [INFO] Selected: "!CHOSEN!"
)
for %%A in ("!CHOSEN!") do for %%B in ("!PARAM_MODE!") do endlocal & set "SCRIPT_TO_RUN=%%~A" & set "PARAM_REQUESTED=%%~B"
exit /b 0

:: ----------------------------------------------------------
:: 6) Cleanup and pause
:: ----------------------------------------------------------
:END_LOGIC
if exist "%PS_FILE%" del /q "%PS_FILE%" >nul 2>&1
if defined REMOTE_ACTIVE if /i "%DELETE_REMOTE_AFTER_RUN%"=="yes" if exist "%DOWNLOADED_SCRIPT%" del /q "%DOWNLOADED_SCRIPT%" >nul 2>&1
if defined REMOTE_ACTIVE if /i "%DELETE_REMOTE_AFTER_RUN%"=="yes" if exist "%DOWNLOAD_FOLDER%" rmdir /s /q "%DOWNLOAD_FOLDER%" >nul 2>&1

popd
if /i "%PAUSE_MODE%"=="always" pause
if /i "%PAUSE_MODE%"=="on_error" (
    if %RC% NEQ 0 pause
    if defined INFO_PAUSE pause
)
exit /b %RC%

# POWERSHELL_PAYLOAD
param(
    [Parameter(Mandatory=$true)][string]$Url,
    [Parameter(Mandatory=$true)][string]$ExpectedName,
    [Parameter(Mandatory=$true)][string]$DownloadFolder,
    [Parameter(Mandatory=$true)][string]$Profile,
    [int]$TimeoutSeconds = 180
)

$ErrorActionPreference = 'Stop'

function Find-Edge {
    $roots = @(
        [Environment]::GetFolderPath([Environment+SpecialFolder]::ProgramFilesX86),
        [Environment]::GetFolderPath([Environment+SpecialFolder]::ProgramFiles),
        [Environment]::GetFolderPath([Environment+SpecialFolder]::LocalApplicationData)
    )
    foreach ($root in $roots) {
        if ($root) {
            $candidate = Join-Path $root 'Microsoft\Edge\Application\msedge.exe'
            if (Test-Path -LiteralPath $candidate) { return $candidate }
        }
    }
    throw 'Microsoft Edge executable msedge.exe was not found.'
}

function Get-FreePort {
    $listener = [Net.Sockets.TcpListener]::new([Net.IPAddress]::Loopback, 0)
    $listener.Start()
    $port = ([Net.IPEndPoint]$listener.LocalEndpoint).Port
    $listener.Stop()
    return $port
}

function Receive-WebSocketText {
    param([Net.WebSockets.ClientWebSocket]$Socket)
    $buffer = New-Object byte[] 65536
    $stream = New-Object IO.MemoryStream
    do {
        $segment = [ArraySegment[byte]]::new($buffer)
        $result = $Socket.ReceiveAsync($segment, [Threading.CancellationToken]::None).GetAwaiter().GetResult()
        if ($result.MessageType -eq [Net.WebSockets.WebSocketMessageType]::Close) {
            throw 'The Edge DevTools WebSocket was closed.'
        }
        $stream.Write($buffer, 0, $result.Count)
    } while (-not $result.EndOfMessage)
    return [Text.Encoding]::UTF8.GetString($stream.ToArray())
}

function Send-Cdp {
    param(
        [Net.WebSockets.ClientWebSocket]$Socket,
        [ref]$NextId,
        [string]$Method,
        [hashtable]$Parameters = @{}
    )
    $id = $NextId.Value
    $NextId.Value++
    $payload = @{ id=$id; method=$Method; params=$Parameters } | ConvertTo-Json -Depth 20 -Compress
    $bytes = [Text.Encoding]::UTF8.GetBytes($payload)
    $segment = [ArraySegment[byte]]::new($bytes)
    $Socket.SendAsync($segment, [Net.WebSockets.WebSocketMessageType]::Text, $true, [Threading.CancellationToken]::None).GetAwaiter().GetResult() | Out-Null

    while ($true) {
        $message = Receive-WebSocketText -Socket $Socket | ConvertFrom-Json
        if ($message.id -eq $id) {
            if ($message.error) { throw "CDP $Method failed: $($message.error.message)" }
            return $message.result
        }
    }
}

$edge = Find-Edge
$port = Get-FreePort
$downloadFull = [IO.Path]::GetFullPath($DownloadFolder)
$expectedPath = Join-Path $downloadFull $ExpectedName

New-Item -ItemType Directory -Force -Path $downloadFull, $Profile | Out-Null
Remove-Item -LiteralPath $expectedPath -Force -ErrorAction SilentlyContinue
Get-ChildItem -LiteralPath $downloadFull -Filter '*.crdownload' -ErrorAction SilentlyContinue | Remove-Item -Force -ErrorAction SilentlyContinue

Write-Host "[INFO] Edge: $edge"
Write-Host "[INFO] Download folder: $downloadFull"
Write-Host '[INFO] Opening SharePoint. Complete sign-in if requested.'

$arguments = @(
    "--remote-debugging-port=$port",
    '--remote-allow-origins=*',
    "--user-data-dir=$Profile",
    '--no-first-run',
    '--no-default-browser-check',
    $Url
)
Start-Process -FilePath $edge -ArgumentList $arguments | Out-Null

$deadline = [DateTime]::UtcNow.AddSeconds($TimeoutSeconds)
$target = $null
while ([DateTime]::UtcNow -lt $deadline -and -not $target) {
    try {
        $targets = Invoke-RestMethod -Uri "http://127.0.0.1:$port/json/list" -TimeoutSec 2
        $target = $targets | Where-Object {
            $_.type -eq 'page' -and $_.url -like '*sharepoint.com*'
        } | Select-Object -First 1
    } catch {}
    if (-not $target) { Start-Sleep -Milliseconds 300 }
}
if (-not $target) { throw 'Could not find the SharePoint page through Edge DevTools.' }

$socket = [Net.WebSockets.ClientWebSocket]::new()
$socket.ConnectAsync([Uri]$target.webSocketDebuggerUrl, [Threading.CancellationToken]::None).GetAwaiter().GetResult() | Out-Null
$nextId = 1

try {
    Send-Cdp -Socket $socket -NextId ([ref]$nextId) -Method 'Runtime.enable' | Out-Null
    Send-Cdp -Socket $socket -NextId ([ref]$nextId) -Method 'Page.enable' | Out-Null
    try {
        Send-Cdp -Socket $socket -NextId ([ref]$nextId) -Method 'Page.setDownloadBehavior' -Parameters @{
            behavior = 'allow'
            downloadPath = $downloadFull
        } | Out-Null
    } catch {
        Write-Host '[INFO] Edge did not accept Page.setDownloadBehavior; profile download settings will apply.'
    }

    $clickScript = @'
(() => {
  const seen = new Set();
  const all = [];
  function walk(root) {
    if (!root || seen.has(root)) return;
    seen.add(root);
    let nodes = [];
    try { nodes = Array.from(root.querySelectorAll('*')); } catch (_) {}
    for (const el of nodes) {
      all.push(el);
      if (el.shadowRoot) walk(el.shadowRoot);
      if (el.tagName === 'IFRAME') {
        try { if (el.contentDocument) walk(el.contentDocument); } catch (_) {}
      }
    }
  }
  walk(document);

  function text(el) {
    return [
      el.getAttribute && el.getAttribute('aria-label'),
      el.getAttribute && el.getAttribute('title'),
      el.getAttribute && el.getAttribute('data-automationid'),
      el.getAttribute && el.getAttribute('name'),
      el.innerText
    ].filter(Boolean).join(' ').trim();
  }

  const candidates = all.filter(el => {
    const value = text(el);
    return /(^|\s)download(\s|$)/i.test(value) || /download/i.test(value);
  });

  const visible = candidates.filter(el => {
    const r = el.getBoundingClientRect();
    const s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none';
  });

  const preferred = visible.find(el =>
    /^(BUTTON|A)$/.test(el.tagName) || el.getAttribute('role') === 'button'
  ) || visible[0];

  if (!preferred) {
    return {clicked:false, candidates:candidates.slice(0,10).map(text)};
  }

  preferred.scrollIntoView({block:'center'});
  preferred.click();
  return {clicked:true, tag:preferred.tagName, description:text(preferred)};
})()
'@

    $clicked = $false
    while ([DateTime]::UtcNow -lt $deadline -and -not $clicked) {
        $result = Send-Cdp -Socket $socket -NextId ([ref]$nextId) -Method 'Runtime.evaluate' -Parameters @{
            expression = $clickScript
            returnByValue = $true
            awaitPromise = $true
        }
        $value = $result.result.value
        if ($value.clicked) {
            Write-Host "[OK] Selected SharePoint Download control: $($value.description)"
            $clicked = $true
            break
        }
        Start-Sleep -Milliseconds 500
    }

    if (-not $clicked) { throw 'The SharePoint Download control was not found before timeout.' }

    $stableLength = -1L
    $stableChecks = 0
    while ([DateTime]::UtcNow -lt $deadline) {
        if (Test-Path -LiteralPath $expectedPath) {
            $item = Get-Item -LiteralPath $expectedPath
            $partial = Test-Path -LiteralPath ($expectedPath + '.crdownload')
            if (-not $partial -and $item.Length -gt 0) {
                if ($item.Length -eq $stableLength) { $stableChecks++ }
                else { $stableLength = $item.Length; $stableChecks = 0 }
                if ($stableChecks -ge 2) {
                    Write-Host "[SUCCESS] Download completed: $expectedPath"
                    exit 0
                }
            }
        }
        Start-Sleep -Milliseconds 500
    }

    throw "The Download control was selected, but $ExpectedName did not appear before timeout."
}
finally {
    try { $socket.Abort() } catch {}
    $socket.Dispose()

    try {
        Get-CimInstance Win32_Process -Filter "Name = 'msedge.exe'" |
            Where-Object { $_.CommandLine -like "*$Profile*" } |
            ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
    } catch {}
}
