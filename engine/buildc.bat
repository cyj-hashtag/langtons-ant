@echo off
call "D:\Workspace4All\Msime\toolchains\vs2022\VC\Auxiliary\Build\vcvars64.bat" >nul 2>&1
cd /d "%~dp0"
D:\.elan_20241107\.elan\toolchains\stable\bin\clang.exe --target=x86_64-pc-windows-msvc -x c++ -std=c++20 -O3 -march=znver3 -mavx512f -mavx512bw -mavx512vl -mavx512dq -D_ALLOW_COMPILER_AND_STL_VERSION_MISMATCH -Wno-everything -fuse-ld=lld -Xclang --dependent-lib=libcmt %1.cpp -o %1_c.exe
