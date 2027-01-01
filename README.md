# Mini Projects

A collection of small Python projects. The main project here is **DaVinci Resolve Night Light Control**, a Windows tray app that temporarily turns off Windows Night Light while DaVinci Resolve is running.

## DaVinci Resolve Night Light Control

The app checks for `Resolve.exe` every three seconds. When Resolve opens, it checks the current Night Light state. If Night Light is on, the app turns it off and turns it back on after Resolve closes. If Night Light was already off, it leaves it off. The app also handles Resolve being open when the monitor starts.

The tray menu has **Enabled** (pause or resume monitoring), **Reload** (reset Resolve detection), and **Exit**. While monitoring is enabled, `Ctrl+Alt+N` manually toggles Night Light. The app writes `davinci-night-light.log` beside the script or executable.

### Requirements

- Windows with a working Night Light feature.
- DaVinci Resolve, whose process is named `Resolve.exe`.
- For running the source: Python and the `psutil`, `keyboard`, `pystray`, and `Pillow` packages. Python 3.14 was used for the local test and EXE build.

### Run the source

From this repository's directory in PowerShell:

```powershell
py -3 -m pip install psutil keyboard pystray pillow
py -3 davinci-dependent-night-light-control.pyw
```

Use the same Python interpreter for both commands. The `.pyw` file runs without a console when opened through its Windows file association; check the log if the tray icon does not appear. Keep the app running while using Resolve.

### Run the executable

Download `DaVinciNightLightControl-windows-x64.exe` from a [repository release](https://github.com/nathanlobo/mini-projects/releases) when one is published. Put it in a folder where you can write files, then run it. It does not require a separate Python installation. A yellow icon in the system tray shows that it is running; use **Exit** in the tray menu to stop it. The EXE does not install itself or start automatically with Windows. The release also includes a SHA-256 checksum file and a copy of the license.

To build the EXE yourself on Windows:

```powershell
py -3.14 -m pip install --requirement requirements-davinci-release.txt
py -3.14 -m PyInstaller --onefile --windowed --name DaVinciNightLightControl-windows-x64 davinci-dependent-night-light-control.pyw
```

The output is `dist\DaVinciNightLightControl-windows-x64.exe`. The `build/`, `dist/`, and `.spec` files are generated locally and ignored by Git.

### Publishing a new DaVinci release

Add a release notes file named `release-notes/davinci-night-light-vX.Y.Z.md`, commit it with the source changes, and tag that commit `davinci-night-light-vX.Y.Z`. Push the commit and tag. The [release workflow](.github/workflows/release-davinci-night-light.yml) builds the Windows EXE and attaches it, a SHA-256 checksum file, and the license to the GitHub release. Tags for other mini projects do not trigger this workflow.

### Limits and troubleshooting

- This is Windows-only. It reads and changes the current user's Night Light state in Windows CloudStore registry data, an undocumented format that may differ on other Windows versions. It was tested locally on one Windows 11 PC, not on every PC.
- The app reacts when Resolve starts or stops; it does not repeatedly force Night Light off if you change it manually while Resolve stays open.
- Exiting the app while Resolve is open stops monitoring, so it will not restore Night Light when Resolve later closes.
- If nothing happens, check that `Resolve.exe` is running, that monitoring is enabled in the tray menu, and that `davinci-night-light.log` contains no errors. Keep the executable in a writable folder so it can create the log.

## Other projects

The other scripts in this repository are independent mini projects with their own dependencies. The DaVinci app does not depend on them.

## License

This repository is available under the [GNU General Public License version 3](LICENSE).
