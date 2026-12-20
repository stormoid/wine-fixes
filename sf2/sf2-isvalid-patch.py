#!/usr/bin/env python3
"""Strike Fighters 2 (ThirdWire) - Wine startup crash fix.

Wine's ID3D10Effect::IsValid() is a stub that always returns FALSE, so
GraphicsEngineDX10.dll discards every shader effect and then crashes on a
NULL pointer. This flips one conditional jump (jne -> jmp) so the game
skips that check. A backup is written next to the DLL.

Usage:  python3 sf2-isvalid-patch.py "/path/to/Strike Fighters 2"
        python3 sf2-isvalid-patch.py "/path/to/Strike Fighters 2" --revert
"""
import os, shutil, sys

PATTERN = bytes.fromhex("8b510c50ffd285c075238b45ec")  # call [vtbl+0Ch] (IsValid); test eax,eax; jne
JNE_AT = 8                                              # offset of the 0x75 byte inside PATTERN

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    dll = os.path.join(sys.argv[1], "Core", "GraphicsEngineDX10.dll")
    bak = dll + ".orig"
    if not os.path.isfile(dll):
        sys.exit(f"not found: {dll}")
    if "--revert" in sys.argv:
        if not os.path.isfile(bak):
            sys.exit("no backup to restore")
        shutil.copy2(bak, dll)
        sys.exit("restored original DLL")
    data = bytearray(open(dll, "rb").read())
    patched = PATTERN[:JNE_AT] + b"\xeb" + PATTERN[JNE_AT + 1:]
    if data.count(patched) == 1:
        sys.exit("already patched")
    if data.count(PATTERN) != 1:
        sys.exit("pattern not found exactly once - unknown DLL version, nothing changed")
    off = data.find(PATTERN) + JNE_AT
    if not os.path.exists(bak):
        shutil.copy2(dll, bak)
    data[off] = 0xEB
    open(dll, "wb").write(data)
    print(f"patched {dll} at offset {off:#x} (75 -> EB); backup: {bak}")

main()
