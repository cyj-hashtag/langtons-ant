@echo off
call "D:\Workspace4All\Msime\toolchains\vs2022\VC\Auxiliary\Build\vcvars64.bat" >nul 2>&1
cd /d "%~dp0"
cl /nologo /O2 /Oi /Ot /std:c++20 /arch:AVX512 /EHsc /MT /c /FAs /Fa%1.asm %1.cpp /Fo:%1_asm.obj
