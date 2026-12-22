// game_build.h - vr_mod_genAI port: refuse to patch any BH6.exe other than the one verified.
//
// Every absolute address in this port was re-derived for the Steam executable
//   FileVersion 1.0.6.165, PE timestamp 0x51960399 (2013-05-17), SizeOfImage 0x014A1000
//   SHA-256 7D30DFD5F04B8090A41F0586E7C27D676D2BB0FBEAE9C17632574BB13E1AD4F6
// The upstream project targets a different build, whose addresses do not match this one.
#pragma once
#include <windows.h>

namespace re6vr {

inline bool game_build_supported() {
    const HMODULE game = GetModuleHandleW(L"BH6.exe");
    if (!game) return false;
    const unsigned char *base = reinterpret_cast<const unsigned char *>(game);
    const IMAGE_DOS_HEADER *dos = reinterpret_cast<const IMAGE_DOS_HEADER *>(base);
    if (dos->e_magic != IMAGE_DOS_SIGNATURE) return false;
    const IMAGE_NT_HEADERS32 *nt =
        reinterpret_cast<const IMAGE_NT_HEADERS32 *>(base + dos->e_lfanew);
    return nt->Signature == IMAGE_NT_SIGNATURE &&
           reinterpret_cast<UINT_PTR>(game) == 0x00400000u &&
           nt->FileHeader.TimeDateStamp == 0x51960399u &&
           nt->OptionalHeader.SizeOfImage == 0x014A1000u;
}

} // namespace re6vr
