type "%~dp0buildtools.vsconfig"
start /wait "" "%~dp0vs_BuildTools_2017.exe" --config "%~dp0buildtools.vsconfig" --quiet --norestart --wait
echo %ERRORLEVEL%
"%ProgramFiles(x86)%\Microsoft Visual Studio\Installer\vswhere.exe" -products * -requiresAny -property installationPath