#!/usr/bin/env python3
"""Sticky notes for Ubuntu desktop. No sudo needed.
Run:          python3 stickynotes-portable.py
Add to menu:  python3 stickynotes-portable.py --install
"""
import json, os, shutil, sys
import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, Gdk, Gio, GLib

DIR = os.path.expanduser("~/.local/share/stickynotes")
FILE = os.path.join(DIR, "notes.json")
COLORS = ["#fff3a3", "#ffc8dd", "#c7f0bd", "#bde0fe", "#e2d1f9"]
CSS = "".join(
    f"window.c{i} headerbar {{ background: {c}; color: #222; }}"
    f"window.c{i} textview text {{ background-color: {c}; color: #222; caret-color: #222; }}"
    f"window.c{i} headerbar button {{ background: {c}; color: #222; }}"
    for i, c in enumerate(COLORS))
ICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M8 8h48v34L42 56H8z" fill="#ffd84d"/>
<path d="M56 42H42v14z" fill="#d9a800"/>
<path d="M17 21h30M17 30h30M17 39h18" stroke="#5c4a00" stroke-width="4" stroke-linecap="round"/>
</svg>"""

def install():
    target = os.path.expanduser("~/.local/bin/stickynotes")
    apps = os.path.expanduser("~/.local/share/applications")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    os.makedirs(apps, exist_ok=True)
    if os.path.realpath(__file__) != os.path.realpath(target):
        shutil.copy(__file__, target)
    os.chmod(target, 0o755)
    with open(os.path.join(apps, "stickynotes.desktop"), "w") as f:
        f.write("[Desktop Entry]\nType=Application\nName=Sticky Notes\n"
                f'Exec="{target}"\nIcon=accessories-text-editor\nCategories=Utility;\n')
    print("Installed. Search for 'Sticky Notes' in your applications.")

class App(Gtk.Application):
    def __init__(self):
        super().__init__(application_id="local.stickynotes",
                         flags=Gio.ApplicationFlags.FLAGS_NONE)
        self.notes, self.pending = [], 0

    def do_startup(self):
        Gtk.Application.do_startup(self)
        css = Gtk.CssProvider()
        css.load_from_data(CSS.encode())
        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(), css, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)

    def do_activate(self):
        if self.notes:
            for note in self.notes:
                note["win"].present()
            return
        for data in self.load() or [{}]:
            self.add(data)

    def load(self):
        os.makedirs(DIR, mode=0o700, exist_ok=True)
        try:
            with open(FILE, encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return []
        except ValueError:
            os.replace(FILE, FILE + ".bak")  # keep the damaged file
            return []

    def add(self, data=None):
        data = data or {}
        win = Gtk.ApplicationWindow(application=self)
        win.set_default_size(*data.get("size", [280, 260]))
        bar = Gtk.HeaderBar(title="Note", show_close_button=True)
        win.set_titlebar(bar)
        view = Gtk.TextView(wrap_mode=Gtk.WrapMode.WORD_CHAR,
                            left_margin=10, right_margin=10, top_margin=8)
        view.get_buffer().set_text(data.get("text", ""))
        scroll = Gtk.ScrolledWindow()
        scroll.add(view)
        win.add(scroll)
        note = {"win": win, "buf": view.get_buffer(),
                "color": data.get("color", 0) % len(COLORS)}

        def button(label, callback, end=False):
            b = Gtk.Button(label=label)
            b.connect("clicked", lambda _: callback())
            (bar.pack_end if end else bar.pack_start)(b)
        button("New", self.new_note)
        button("Color", lambda: self.recolor(note))
        button("Delete", lambda: self.delete(note), end=True)

        note["buf"].connect("changed", lambda _: self.schedule())
        win.connect("size-allocate", lambda *_: self.schedule())
        win.connect("delete-event", self.close)
        self.notes.append(note)
        win.get_style_context().add_class(f"c{note['color']}")
        win.show_all()
        view.grab_focus()

    def new_note(self):
        self.add()
        self.schedule()

    def recolor(self, note):
        style = note["win"].get_style_context()
        style.remove_class(f"c{note['color']}")
        note["color"] = (note["color"] + 1) % len(COLORS)
        style.add_class(f"c{note['color']}")
        self.schedule()

    def delete(self, note):
        start, end = note["buf"].get_bounds()
        if note["buf"].get_text(start, end, True).strip():
            ask = Gtk.MessageDialog(transient_for=note["win"], modal=True,
                                    buttons=Gtk.ButtonsType.YES_NO,
                                    text="Delete this note permanently?")
            answer = ask.run()
            ask.destroy()
            if answer != Gtk.ResponseType.YES:
                return
        self.notes.remove(note)
        self.save()
        note["win"].destroy()

    def schedule(self):
        if self.pending:
            GLib.source_remove(self.pending)
        self.pending = GLib.timeout_add(500, self.save)

    def save(self):
        if self.pending:
            GLib.source_remove(self.pending)
            self.pending = 0
        data = [{"text": n["buf"].get_text(*n["buf"].get_bounds(), True),
                 "color": n["color"], "size": list(n["win"].get_size())}
                for n in self.notes]
        with open(FILE + ".tmp", "w", encoding="utf-8") as f:
            json.dump(data, f)
        os.replace(FILE + ".tmp", FILE)
        return False

    def close(self, *_):
        self.save()
        self.quit()
        return True

if __name__ == "__main__":
    if "--install" in sys.argv:
        install()
    else:
        sys.exit(App().run(sys.argv))
