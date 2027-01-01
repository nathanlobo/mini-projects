# DaVinci Resolve Night Light Control v1.0.0

First public Windows release of the DaVinci Resolve Night Light tray app.

## What it does

- Checks for `Resolve.exe` every three seconds.
- Turns Night Light off when Resolve opens if it was on, then restores it when Resolve closes.
- Leaves Night Light off if it was off before Resolve opened.
- Provides a tray menu, `Ctrl+Alt+N` toggle, and a rotating log beside the EXE.

## Download

Download `DaVinciNightLightControl-windows-x64.exe` below and run it from a writable folder. Python is not required. `SHA256SUMS.txt` contains the EXE's SHA-256 checksum; `LICENSE.txt` contains the GNU GPL v3 license.

## Compatibility

This release is for Windows x64 with Windows Night Light and DaVinci Resolve installed. It uses an undocumented Windows Night Light registry format. It was tested on one Windows 11 PC, so compatibility with other Windows versions and displays is not guaranteed. See the [README](https://github.com/nathanlobo/mini-projects#davinci-resolve-night-light-control) for setup and troubleshooting.
