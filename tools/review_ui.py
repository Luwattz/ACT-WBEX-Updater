# Copyright (c) 2026 Intelligent Efficiency Team
# SPDX-License-Identifier: MIT
"""Windows development check. Print only client areas created by this process."""
from __future__ import annotations

import argparse
import ctypes
from datetime import datetime
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import time
from tkinter import Toplevel, ttk
from unittest.mock import patch

from . import wbex_updater_gui as gui


def capture(window, file):
    import win32gui
    import win32ui
    from PIL import Image

    window.update()
    time.sleep(.08)
    window.update()
    width, height = window.winfo_width(), window.winfo_height()
    hwnd = win32gui.GetParent(window.winfo_id())
    dc = win32gui.GetDC(hwnd)
    ref = win32ui.CreateDCFromHandle(dc)
    target = ref.CreateCompatibleDC()
    bitmap = win32ui.CreateBitmap()
    try:
        bitmap.CreateCompatibleBitmap(ref, width, height)
        target.SelectObject(bitmap)
        if not ctypes.windll.user32.PrintWindow(ctypes.c_void_p(hwnd),
                                               ctypes.c_void_p(target.GetSafeHdc()), 3):
            raise RuntimeError("PrintWindow failed")
        image = Image.frombytes("RGB", (width, height), bitmap.GetBitmapBits(True), "raw", "BGRX")
        if image.getcolors(16) is not None:
            raise RuntimeError("Empty render: " + file.name)
        image.save(file)
    finally:
        target.DeleteDC()
        win32gui.ReleaseDC(hwnd, dc)
        win32gui.DeleteObject(bitmap.GetHandle())


def check_layout(parent, issues):
    """Use real post-layout measurements, including labels set to width=1."""
    boxes = []
    for child in parent.winfo_children():
        if isinstance(child, Toplevel) or not child.winfo_ismapped():
            continue
        x, y = child.winfo_x(), child.winfo_y()
        w, h = child.winfo_width(), child.winfo_height()
        if min(x, y) < 0 or x + w > parent.winfo_width() or y + h > parent.winfo_height():
            issues.append(f"{child}: outside parent")
        if isinstance(child, (ttk.Button, ttk.Label)):
            style = child.cget("style")
            text = str(child.cget("text"))
            face = gui.font.Font(parent, font=ttk.Style(parent).lookup(style, "font"))
            if face.measure(text) > w or face.metrics("linespace") > h:
                issues.append(f"{child}: text clipped")
        for other, left, top, right, bottom in boxes:
            if x < right and x + w > left and y < bottom and y + h > top:
                issues.append(f"{child} overlaps {other}")
        boxes.append((child, x, y, x + w, y + h))
        check_layout(child, issues)


def render(scale, folder, root, report):
    window = gui.create_window()
    window._ld_ui_scale = scale
    window._ld_dpi = scale * 96
    window.tk.call("tk", "scaling", window._ld_dpi / 72)
    errors = []
    window.report_callback_exception = lambda _, exc, tb: errors.append(str(exc))
    installations = [Path(r"C:\Program Files\ANSYS Inc\v241"), Path(r"C:\Ansys\v261")]
    with patch.object(gui, "detect_ansys_installations", return_value=installations), \
            patch.object(gui.UpdaterApp, "enable_file_drop"), patch.object(gui.UpdaterApp, "update_worker"):
        app = gui.UpdaterApp(window, root=root)

        def snap(state, target=window, expected_paths=None):
            name = f"{int(scale * 100)}-{state}"
            capture(target, folder / (name + ".png"))
            issues = []
            check_layout(target, issues)
            if target is not window:
                actions = [button for frame in target.winfo_children()
                           for button in frame.winfo_children() if isinstance(button, ttk.Button)]
                if len(actions) != 2 or any(not b.winfo_ismapped() or b.winfo_height() < b.winfo_reqheight()
                                            for b in actions):
                    issues.append("Dialog actions clipped")
            if target is window:
                for widget in (*app.controls, app.theme_switch, app.drop_title, app.version_title):
                    if not widget.winfo_ismapped():
                        issues.append(f"{widget}: required control hidden")
                for a, b in ((app.package_entry, app.ansys_selector),
                             (app.drop_zone, app.ansys_selector.master)):
                    if (a.winfo_x(), a.winfo_width()) != (b.winfo_x(), b.winfo_width()):
                        issues.append("Rows not aligned")
                for entry in (app.package_entry, app.ansys_selector):
                    buttons = entry.master.grid_slaves(row=2, column=gui.GRID["action_column"])
                    if not buttons:
                        issues.append("Missing browse button")
                        continue
                    button = buttons[0]
                    if (entry.winfo_y(), entry.winfo_height()) != (button.winfo_y(), button.winfo_height()):
                        issues.append("Browse button not aligned")
                if expected_paths is not None:
                    if (app.package_entry.get(), app.ansys_selector.get()) != expected_paths:
                        issues.append("Paths changed after theme switch")
            issues.extend(errors)
            errors.clear()
            report[name] = dict(size=[target.winfo_width(), target.winfo_height()],
                                theme=app.theme_mode.get(), issues=issues)

        try:
            window.geometry("+40+40")
            if scale == 1:
                snap("empty")
                app.package.set(r"D:\Plugins\Extension.wbex")
                snap("selected")
                app.check_button.state(["focus"])
                snap("focus")
                app.check_button.state(["!focus"])
                app.package.set(r"D:\Plugins\错误示例.zip")
                snap("invalid")
            window.geometry("%dx%d" % window.minsize())
            app.package.set("D:\\示例\\" + "结构强度分析扩展_" * 8 + "R1-2026.wbex")
            paths = (app.package.get(), app.ansys_root.get())
            app.theme_switch.select("light", animate=False)
            app.theme_switch._focus(True)
            snap("minimum", expected_paths=paths)
            if not app.drop_title.cget("text").endswith(".wbex"):
                report[f"{int(scale * 100)}-minimum"]["issues"].append("Lost extension")
            if scale == 1:
                app.details.append("目标版本 Ansys 2024 R1 (v241)\n" + app.package.get())
                app.show_details()
                snap("details", app.details_window)
                app.details_window.geometry("%dx%d" % gui.WINDOW["dialog_minimum"])
                snap("details-compact", app.details_window)
                app.details_window.destroy()
                app.theme_switch.select("dark", animate=False)
                app.show_licenses()
                dialog = next(w for w in window.winfo_children() if isinstance(w, Toplevel))
                snap("licenses", dialog)
                dialog.geometry("%dx%d" % gui.WINDOW["dialog_minimum"])
                snap("licenses-compact", dialog)
                dialog.destroy()
                app.start(dry_run=True)
                snap("checking", expected_paths=paths)
        finally:
            app.busy = False
            app.progress.stop()
            for callback in window.tk.splitlist(window.tk.call("after", "info")):
                window.tk.call("after", "cancel", callback)
            app.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--label", default="review")
    label = parser.parse_args().label
    if not re.fullmatch(r"[\w-]+", label):
        parser.error("label may only contain letters, numbers, _ and -")
    folder = Path("build/ui-review") / (datetime.now().strftime("%Y%m%d-%H%M%S-%f-") + label)
    folder.mkdir(parents=True)
    report = {}
    with TemporaryDirectory() as tmp:
        for scale in (1, 1.25, 1.5, 2):
            render(scale, folder, Path(tmp), report)
    (folder / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    failures = {name: row["issues"] for name, row in report.items() if row["issues"]}
    print(folder, len(report), "renders", failures or "OK")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
