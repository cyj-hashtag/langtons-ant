@echo off
call "D:\Workspace4All\Msime\toolchains\vs2022\VC\Auxiliary\Build\vcvars64.bat" >nul 2>&1
cd /d "%~dp0"
cl /nologo /O2 /Oi /Ot /GL /std:c++20 /arch:AVX512 /EHsc /MT ..\gpu\%1.cpp /Fe:..\gpu\%1.exe /Fo:%1_g.obj /link /LTCG
