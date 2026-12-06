"""Start RTL Debug Studio: a local server on 127.0.0.1 shown in a native window (pywebview), or in the browser.

  python -m rtl_agent app            native window if pywebview is installed, else your browser
  python -m rtl_agent app --browser  always the browser
"""
from __future__ import annotations

import socket
import threading
import time
import webbrowser


def _free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def launch(browser: bool = False, port: int = 0) -> int:
    import uvicorn

    from ..verify import ensure_tools_on_path
    from .server import Studio, create_app

    ensure_tools_on_path()
    studio = Studio()
    app = create_app(studio)
    port = port or _free_port()
    url = f"http://127.0.0.1:{port}/?token={studio.token}"
    server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=port, log_level="warning"))
    t = threading.Thread(target=server.run, daemon=True)
    t.start()
    for _ in range(100):
        if server.started:
            break
        time.sleep(0.05)

    window = None
    if not browser:
        try:
            import webview  # pywebview: WebKit on macOS, Edge WebView2 on Windows, GTK/Qt on Linux

            class Bridge:
                def pick_folder(self):
                    kind = getattr(getattr(webview, "FileDialog", None), "FOLDER", None) or webview.FOLDER_DIALOG
                    res = window.create_file_dialog(kind)
                    return res[0] if res else ""

            window = webview.create_window("RTL Debug Studio", url, width=1440, height=900, min_size=(1100, 700),
                                           js_api=Bridge())
        except Exception:
            window = None
    if window is not None:
        print(f"RTL Debug Studio is open (local server {url.split('?')[0]}). Close the window to quit.")
        import webview
        webview.start()
    else:
        print(f"RTL Debug Studio: {url}\n(Opening your browser. Press Ctrl+C here to quit.)")
        webbrowser.open(url)
        try:
            while t.is_alive():
                time.sleep(0.5)
        except KeyboardInterrupt:
            pass
    server.should_exit = True
    return 0
