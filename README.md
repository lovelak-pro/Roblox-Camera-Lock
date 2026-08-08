# Roblox Camera Lock Utility

Roblox Camera Lock Utility is a small Windows desktop tool that lets you toggle and hold Roblox's right mouse button with a keyboard shortcut. It is designed for situations where you want hands-free camera control while Roblox is the active window.

The project includes the original Python source code and a ready-to-run Windows executable.

## Showcase
### Roblox in Focus
![image](assets/img/1-preview-v1.0.0.png)
### Roblox Not in Focus
![image](assets/img/2-preview-v1.0.0.png)

## Features

- Press `Ctrl` to toggle the right mouse button while Roblox is focused.
- Press `Esc` to release the right mouse button immediately.
- Press `Insert` to show or hide the utility window.
- Detects whether Roblox is the active window before enabling the hotkey.
- Automatically releases the mouse button if Roblox loses focus.
- Prevents multiple copies of the utility from running at the same time.
- Includes a simple status interface showing the current input state.

## Download and Run

The easiest option is to download and open:

```text
Roblox Camera Lock Utility.exe
```

No Python installation is needed when using the executable. Windows may show a security warning for an unsigned application; only run the file if it came from a source you trust.

## Run From Source

This project is intended for Windows because it uses Windows APIs and global keyboard and mouse input.

### Requirements

- Windows 10 or later
- Python 3
- Microsoft Edge WebView2 Runtime for the desktop interface

Install the Python dependencies:

```bash
pip install keyboard pyautogui pygetwindow pywebview
```

Start the application with:

```bash
python main.py
```

If global hotkeys do not respond, close the application, reopen it as Administrator, and try again. This may be necessary when Roblox is running with higher permissions.

## How It Works

The application is built as a Python desktop utility with an embedded web interface:

- `ctypes` creates a Windows system mutex so only one instance can run.
- `keyboard` listens for the global `Ctrl`, `Esc`, and `Insert` shortcuts.
- `pygetwindow` checks the title of the active window and confirms that Roblox is focused.
- `pyautogui` presses and releases the right mouse button programmatically.
- `pywebview` displays the interface and connects the HTML page to the Python controller.
- HTML, CSS, and JavaScript provide the status window, controls, and live polling display.
- `webbrowser` opens the developer website from the credit link in the application.

The right mouse button is only toggled when a Roblox window is active. When focus changes to another application, the utility releases the button as a safety measure. Cleanup also runs when the application exits so a held mouse button is not left pressed.

## Project Structure

```text
.
├── main.py
├── Roblox Camera Lock Utility.exe
├── assets/
│   └── img/
│       └── logo.png
├── LICENSE
└── README.md
```

## Notes

This utility is an independent community project and is not affiliated with or endorsed by Roblox Corporation. Roblox is a trademark of Roblox Corporation.

Use the tool responsibly and follow the rules of any Roblox experience you play. Keyboard and mouse automation may be restricted by some games or platforms.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for the complete license text.

## Credits

Developed by [Lovelak](https://lovelak.rf.gd).
