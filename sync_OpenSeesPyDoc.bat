@echo off
REM ============================================================================
REM  sync_OpenSeesPyDoc.bat
REM  Synchronizes a local clone with https://github.com/mgrubisic/OpenSeesPyDoc
REM
REM  Usage:
REM     sync_OpenSeesPyDoc.bat                 (repository = folder of this file)
REM     sync_OpenSeesPyDoc.bat "C:\path\to\OpenSeesPyDoc"
REM
REM  What it does:
REM     1. checks that git is installed and the folder is the right repository
REM        (if the folder is empty / not a repository, it clones it)
REM     2. fetches origin, handles uncommitted local changes (commit / stash / abort)
REM     3. pulls origin/<branch> with rebase
REM     4. optionally brings in the changes of the original project (upstream)
REM     5. optionally pushes your local commits to GitHub
REM
REM  Requires Git for Windows (https://git-scm.com/download/win) and a GitHub login
REM  (Git Credential Manager asks for it in the browser on the first push).
REM ============================================================================
setlocal EnableExtensions

REM ------------------------------ settings -----------------------------------
set "REMOTE_URL=https://github.com/mgrubisic/OpenSeesPyDoc.git"
set "BRANCH=master"
REM Original project the fork was made from (used only in step 4). Change if needed.
set "UPSTREAM_URL=https://github.com/zhuminjie/OpenSeesPyDoc.git"
REM ---------------------------------------------------------------------------

if not "%~1"=="" (set "REPO_DIR=%~f1") else (set "REPO_DIR=%~dp0")
if "%REPO_DIR:~-1%"=="\" set "REPO_DIR=%REPO_DIR:~0,-1%"

echo.
echo ===== OpenSeesPyDoc sync =====
echo Folder : %REPO_DIR%
echo Remote : %REMOTE_URL%
echo Branch : %BRANCH%
echo.

where git >nul 2>&1
if errorlevel 1 (
    echo [ERROR] git was not found. Install Git for Windows: https://git-scm.com/download/win
    goto :fail
)

REM ---- 1. repository present? ------------------------------------------------
if not exist "%REPO_DIR%\.git" (
    echo No git repository in this folder.
    set "DIRNOTEMPTY="
    if exist "%REPO_DIR%\*" (
        for /f %%i in ('dir /b "%REPO_DIR%" 2^>nul ^| findstr /v /i /c:"sync_OpenSeesPyDoc.bat"') do set "DIRNOTEMPTY=1"
    )
    if defined DIRNOTEMPTY (
        echo [ERROR] The folder is not empty and is not a git repository.
        echo         Run the script from an empty folder or pass the path of your clone.
        goto :fail
    )
    echo Cloning %REMOTE_URL% ...
    git clone "%REMOTE_URL%" "%REPO_DIR%\_clone_tmp"
    if errorlevel 1 goto :fail
    xcopy "%REPO_DIR%\_clone_tmp\*" "%REPO_DIR%\" /E /H /I /Y /Q >nul
    rmdir /S /Q "%REPO_DIR%\_clone_tmp"
    echo Clone finished.
    goto :done
)

pushd "%REPO_DIR%" || goto :fail

REM ---- origin must point to the right repository -----------------------------
set "ORIGIN="
for /f "delims=" %%i in ('git remote get-url origin 2^>nul') do set "ORIGIN=%%i"
if not defined ORIGIN (
    echo Remote "origin" is missing - adding %REMOTE_URL%
    git remote add origin "%REMOTE_URL%"
) else (
    echo origin = %ORIGIN%
    echo %ORIGIN% | findstr /i /c:"mgrubisic/OpenSeesPyDoc" >nul
    if errorlevel 1 (
        echo [WARNING] origin does not point to mgrubisic/OpenSeesPyDoc.
        choice /C YN /M "Continue anyway"
        if errorlevel 2 goto :failpop
    )
)

REM ---- right branch ------------------------------------------------------------
for /f "delims=" %%i in ('git rev-parse --abbrev-ref HEAD 2^>nul') do set "CURBRANCH=%%i"
if /i not "%CURBRANCH%"=="%BRANCH%" (
    echo [WARNING] Current branch is "%CURBRANCH%", expected "%BRANCH%".
    choice /C YN /M "Switch to %BRANCH%"
    if not errorlevel 2 (
        git checkout %BRANCH%
        if errorlevel 1 goto :failpop
        set "CURBRANCH=%BRANCH%"
    )
)

REM ---- 2. fetch and local changes ----------------------------------------------
echo.
echo [1/4] git fetch origin
git fetch origin --prune
if errorlevel 1 goto :failpop

set "DIRTY="
for /f "delims=" %%i in ('git status --porcelain') do set "DIRTY=1"
set "STASHED="
if defined DIRTY goto :handledirty
:afterdirty

REM ---- 3. pull with rebase -----------------------------------------------------
echo.
echo [2/4] git pull --rebase origin %CURBRANCH%
git pull --rebase origin %CURBRANCH%
if errorlevel 1 (
    echo.
    echo [ERROR] The rebase stopped, most likely because of a conflict.
    echo         Fix the files listed by "git status", then run:
    echo            git add ^<files^>  and  git rebase --continue
    echo         or cancel with:  git rebase --abort
    if defined STASHED echo         Your stashed changes are kept: "git stash list".
    goto :failpop
)

if defined STASHED (
    echo Restoring the stashed changes ...
    git stash pop
    if errorlevel 1 (
        echo [WARNING] The stash could not be applied cleanly. It is kept in "git stash list".
    )
)

REM ---- 4. upstream (optional) ----------------------------------------------------
echo.
choice /C YN /M "[3/4] Also merge changes of the original project (upstream)"
if not errorlevel 2 (
    set "UP="
    for /f "delims=" %%i in ('git remote get-url upstream 2^>nul') do set "UP=%%i"
    if not defined UP git remote add upstream "%UPSTREAM_URL%"
    git fetch upstream
    if errorlevel 1 (
        echo [WARNING] Could not fetch upstream - skipping.
    ) else (
        git merge upstream/%BRANCH% --no-edit
        if errorlevel 1 (
            echo.
            echo [ERROR] Merge conflict with upstream. Resolve the files in "git status", then
            echo         "git add ..." and "git commit", or cancel with "git merge --abort".
            goto :failpop
        )
    )
)

REM ---- 5. push (optional) --------------------------------------------------------
echo.
set "AHEAD=0"
for /f "delims=" %%i in ('git rev-list --count origin/%CURBRANCH%..HEAD 2^>nul') do set "AHEAD=%%i"
if "%AHEAD%"=="0" (
    echo [4/4] Nothing to push - local branch is not ahead of origin/%CURBRANCH%.
) else (
    echo [4/4] %AHEAD% local commits not yet on GitHub:
    git log --oneline origin/%CURBRANCH%..HEAD
    choice /C YN /M "Push to origin/%CURBRANCH% now"
    if not errorlevel 2 (
        git push origin %CURBRANCH%
        if errorlevel 1 (
            echo [ERROR] Push failed. Check your GitHub login / permissions.
            goto :failpop
        )
    )
)

echo.
git status -sb
popd

:done
echo.
echo ===== Done. =====
endlocal
pause
exit /b 0

:handledirty
echo.
echo You have uncommitted local changes:
git status --short
echo.
echo   C = commit all of them now
echo   S = stash them temporarily, they are restored after the pull
echo   A = abort
choice /C CSA /N /M "Choose [C]ommit, [S]tash or [A]bort: "
if errorlevel 3 goto :failpop
if errorlevel 2 goto :dostash
set "MSG="
set /p "MSG=Commit message (no double quotes): "
if not defined MSG set "MSG=Update documentation"
git add -A
git commit -m "%MSG%"
if errorlevel 1 goto :failpop
goto :afterdirty

:dostash
git stash push -u -m "sync_OpenSeesPyDoc auto-stash"
if errorlevel 1 goto :failpop
set "STASHED=1"
goto :afterdirty

:failpop
popd
:fail
echo.
echo ===== Sync stopped because of an error (see the messages above). =====
endlocal
pause
exit /b 1
