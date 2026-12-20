# Wine fixes

Tested fixes for Windows games that crash or misbehave under Wine, Proton and DXVK on Linux.

Blog: https://stormoid.github.io/wine-fixes/

## Strike Fighters 2 (ThirdWire)

Crashes at startup under Wine with a page fault in `graphicsenginedx10+0x334cf`. Wine's `ID3D10Effect::IsValid()` is a stub that always returns FALSE, so the game drops its shader effects and dereferences a null pointer.

- [`sf2/sf2-isvalid-patch.py`](sf2/sf2-isvalid-patch.py): patches one byte in `Core/GraphicsEngineDX10.dll` (jne → jmp at 0x328A7), keeps a `.orig` backup, `--revert` to undo.
- [`sf2/strike-fighters-2-lutris.yml`](sf2/strike-fighters-2-lutris.yml): Lutris installer for `SF2_complete_setup.exe` that applies the patch and pins DXVK 2.3.

Tested on Ubuntu 24.04, Wine 9.0 and wine-ge-8-26, DXVK 2.3, RTX 2070 Super.

No game files are included. The scripts patch your own copy.

## License

The scripts and text here are dedicated to the public domain under [CC0 1.0](LICENSE). Use them however you like, no credit needed.
