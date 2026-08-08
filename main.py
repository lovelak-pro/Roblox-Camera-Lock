import atexit
import ctypes
import webbrowser


INSTANCE_MUTEX_NAME = 'Global\\RobloxCameraLockUtilityInstance'
ERROR_ALREADY_EXISTS = 183


def acquire_single_instance():
    mutex = ctypes.windll.kernel32.CreateMutexW(None, False, INSTANCE_MUTEX_NAME)
    if not mutex:
        return None

    if ctypes.windll.kernel32.GetLastError() == ERROR_ALREADY_EXISTS:
        ctypes.windll.user32.MessageBoxW(
            None,
            'Roblox Camera Lock Utility is already starting or running.\n\nPlease wait for the window to appear.',
            'Already running',
            0x40,
        )
        ctypes.windll.kernel32.CloseHandle(mutex)
        raise SystemExit

    return mutex


instance_mutex = acquire_single_instance()

import keyboard as kb
import pyautogui as py
import pygetwindow as gw
import webview


right_button_held = False
hotkey_pressed = False
controller = None
window = None
UTILITY_WINDOW_TITLE = 'roblox camera lock utility'


def is_roblox_active():
    try:
        active_title = gw.getActiveWindowTitle() or ''
    except Exception:
        return False

    active_title = active_title.strip().lower()
    return 'roblox' in active_title and UTILITY_WINDOW_TITLE not in active_title


def toggle_right_button():
    global right_button_held

    right_button_held = not right_button_held
    if right_button_held:
        py.mouseDown(button='right')
    else:
        py.mouseUp(button='right')


def release_right_button():
    global right_button_held

    if right_button_held:
        py.mouseUp(button='right')
        right_button_held = False


def cleanup():
    release_right_button()
    kb.unhook_all()


class Controller:
    def __init__(self):
        self.window_visible = True
        kb.on_press_key('ctrl', self.handle_hotkey_press)
        kb.on_release_key('ctrl', self.handle_hotkey_release)

    def handle_hotkey_press(self, _event):
        global hotkey_pressed

        if hotkey_pressed:
            return
        hotkey_pressed = True
        if is_roblox_active():
            toggle_right_button()

    def handle_hotkey_release(self, _event):
        global hotkey_pressed

        hotkey_pressed = False

    def get_status(self):
        roblox_active = is_roblox_active()
        if right_button_held and not roblox_active:
            release_right_button()

        return {'active': right_button_held, 'roblox_active': roblox_active}

    def close(self):
        cleanup()
        if window is not None:
            window.destroy()

    def toggle_visibility(self):
        if window is not None:
            if self.window_visible:
                window.hide()
                self.window_visible = False
            else:
                window.show()
                self.window_visible = True

    def open_website(self):
        webbrowser.open('https://lovelak.rf.gd')

HTML = r'''
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Roblox Camera Lock Utility</title>
<style>
:root {
  color-scheme: dark;
  --bg: #0e141b;
  --surface: #17212c;
  --surface-2: #1e2b39;
  --text: #edf4f7;
  --muted: #8fa2b2;
  --teal: #62d5c2;
  --green: #7be3a1;
  --yellow: #f3ca68;
  --red: #f58b8b;
}
* { box-sizing: border-box; }
html { height: 100%; overflow: hidden; }
body {
  margin: 0;
    height: 100%;
    min-width: 0;
    min-height: 0;
    overflow: hidden;
  background: var(--bg);
  color: var(--text);
  font-family: "Aptos", "Segoe UI", sans-serif;
}
.titlebar { display: flex; align-items: center; height: 42px; padding: 0 14px; background: #121a22; border-bottom: 1px solid #24323f; -webkit-app-region: drag; }
.brand-mark { display: grid; place-items: center; width: 28px; height: 28px; margin-right: 9px; color: #092126; background: linear-gradient(135deg, #8ff5df 0%, #42c7c7 52%, #4b83e8 100%); border-radius: 7px; box-shadow: 0 0 14px rgba(98, 213, 194, .35); font-size: 15px; font-weight: 800; }
.titlebar-title { color: var(--text); font-size: 12px; font-weight: 700; }
.window-actions { display: flex; gap: 4px; margin-left: auto; -webkit-app-region: no-drag; }
.window-action { display: flex; align-items: center; justify-content: center; width: 28px; height: 25px; padding: 0; color: var(--muted); background: transparent; font-size: 16px; font-weight: 400; line-height: 1; }
.window-action:hover { color: var(--text); background: var(--surface-2); }
.window-action.close:hover { color: #fff; background: #bd4f5d; }
.shell { width: 100%; max-width: 430px; margin: 0 auto; padding: 15px 27px 11px; }
.eyebrow { color: var(--teal); font-size: 11px; font-weight: 700; letter-spacing: 2px; }
h1 { margin: 6px 0 4px; font-size: 24px; letter-spacing: .2px; }
.subtitle { margin: 0; color: var(--muted); font-size: 14px; }
.status-card { margin-top: 14px; padding: 14px 19px; background: var(--surface); border: 1px solid #22313e; border-radius: 9px; }
.label { color: var(--muted); font-size: 11px; font-weight: 700; letter-spacing: 1.5px; }
.status-heading { display: flex; align-items: center; justify-content: space-between; }
.status { display: flex; align-items: center; gap: 10px; margin: 9px 0 12px; font-size: 19px; font-weight: 700; color: var(--yellow); }
.dot { width: 11px; height: 11px; border-radius: 50%; background: var(--yellow); box-shadow: 0 0 13px currentColor; }
.active .dot { background: var(--green); }
.active .status { color: var(--green); }
.target { color: var(--muted); font-size: 13px; }
.target.ok { color: var(--green); }
.target.blocked { color: var(--red); }
.status-heading .value { padding: 4px 10px; color: var(--teal); background: var(--surface-2); border: 1px solid #2c4353; border-radius: 5px; font-size: 12px; font-weight: 700; }
button { border: 0; border-radius: 6px; padding: 11px 15px; color: #081315; background: var(--teal); font: 700 12px "Aptos", "Segoe UI", sans-serif; cursor: pointer; }
button:hover { background: #8ce7d8; }
.help { margin-top: 15px; padding-top: 13px; border-top: 1px solid #22313e; }
.help p { margin: 9px 0 0; color: var(--muted); font-size: 13px; line-height: 1.55; }
.footer { margin-top: 12px; color: #657887; font-size: 11px; line-height: 1.35; }
.credit { margin-top: 8px; color: #657887; font-size: 11px; text-align: center; }
.credit a { color: var(--teal); text-decoration: none; }
.credit a:hover { text-decoration: underline; }
</style>
</head>
<body>
<header class="titlebar">
    <div class="brand-mark">R</div>
    <div class="titlebar-title">Roblox Camera Lock Utility</div>
    <div class="window-actions">
        <button class="window-action close" onclick="closeWindow()" aria-label="Close">&times;</button>
    </div>
</header>
<main class="shell">
  <div class="eyebrow">ROBLOX UTILITY</div>
    <h1>Roblox Camera Lock Utility</h1>
  <p class="subtitle">A quiet, focused tool for hands-free camera control.</p>

  <section id="statusCard" class="status-card">
        <div class="status-heading">
            <div class="label">CURRENT STATUS</div>
            <div class="value">Ctrl</div>
        </div>
    <div class="status"><span class="dot"></span><span id="statusText">READY</span></div>
    <div id="targetText" class="target">Checking active window...</div>
  </section>

  <section class="help">
    <div class="label">HOW IT WORKS</div>
    <p>Press Ctrl while Roblox is focused to toggle right-click. Esc releases it. Insert shows or hides this window.</p>
  </section>

  <div class="footer">Roblox must be the active window. Run the app as Administrator if global hotkeys do not respond.</div>
    <div class="credit">Developed By <a href="#" onclick="openWebsite(); return false;">Lovelak</a></div>
</main>
<script>
function closeWindow() {
    pywebview.api.close();
}
function openWebsite() {
    pywebview.api.open_website();
}
function update(data) {
  const card = document.getElementById('statusCard');
  card.classList.toggle('active', data.active);
  document.getElementById('statusText').textContent = data.active ? 'RIGHT CLICK HELD' : 'READY';
  const target = document.getElementById('targetText');
  target.textContent = data.roblox_active ? 'Roblox detected - hotkey enabled' : 'Roblox not detected - hotkey passes through';
  target.className = `target ${data.roblox_active ? 'ok' : 'blocked'}`;
}
async function poll() {
  if (window.pywebview && pywebview.api) update(await pywebview.api.get_status());
  setTimeout(poll, 300);
}
window.addEventListener('pywebviewready', poll);
</script>
</body>
</html>
'''

controller = Controller()
atexit.register(cleanup)
kb.add_hotkey('esc', release_right_button)
kb.add_hotkey('insert', controller.toggle_visibility)
window = webview.create_window('Roblox Camera Lock Utility', html=HTML, js_api=controller, width=430, height=480, resizable=False, frameless=True, easy_drag=True, on_top=True)
webview.start(gui='edgechromium')
