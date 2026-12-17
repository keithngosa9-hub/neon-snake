# Neon Snake

Neon Snake is a desktop arcade game built with Python and pygame-ce. Guide the
snake around the neon-lit board, collect food, and avoid the walls and your
own tail. Created by Zambia Digital Solutions (ZDS).

## Features

- Dark neon arcade styling
- Arrow-key and WASD movement
- Start screen and pause/resume controls
- Persistent high score stored in the user's application data directory
- Standalone Windows executable build

## Controls

| Key | Action |
| --- | --- |
| Arrow keys or W/A/S/D | Move |
| Space | Start |
| P | Pause or resume |
| R | Restart after game over |
| Esc | Exit |

## Windows installation

1. Download `NeonSnake.exe` from the project's GitHub Releases page.
2. Save it to a folder where you can write files, such as Downloads.
3. Double-click `NeonSnake.exe` to play. Python is not needed to run the
   standalone executable.

The high score is saved at
`%APPDATA%\Zambia Digital Solutions\Neon Snake\high_score.json`.

## Developer setup

Use Python 3.14 on Windows, then run these commands from the project directory
in PowerShell:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python snake_source.py
```

The verified development environment used Python 3.14.7, pygame-ce 2.5.8, and
PyInstaller 6.22.3.

## Build a standalone executable

From the project directory, with the virtual environment activated:

```powershell
python -m PyInstaller --clean --noconfirm NeonSnake.spec
```

The executable is written to `dist\NeonSnake.exe`. The spec file resolves its
source and icon relative to the spec's own directory. Keep the pinned
dependencies and Python/Windows build environment consistent when repeating a
build.

## Credits

Neon Snake is a Zambia Digital Solutions (ZDS) project.
