import tkinter as tk
from tkinter import Button
from doc_task import text_extractor
import ctypes
from gui import save_Style_And_Exit as state

class Sidebar(tk.Frame):
    def __init__(self, parent, root):
        super().__init__(parent, bg="#222222")
        self.root = root
        self._build_ui()

    def _build_ui(self):
        Button(self, text="T+", command=lambda: [state.set_style('normal'), self.root.destroy()]).pack(side="left", padx=2)
        Button(self, text="H1", command=lambda: [state.set_style('h1'), self.root.destroy()]).pack(side="left", padx=2)
        Button(self, text="H2", command=lambda: [state.set_style('h2'), self.root.destroy()]).pack(side="left", padx=2)
        Button(self, text="Bullet", command=lambda: [state.set_style('bullet'), self.root.destroy()]).pack(side="left", padx=2)
        Button(self, text="Bold", command=lambda: [state.set_style('bold'), self.root.destroy()]).pack(side="left", padx=2)
        Button(self, text="Italic", command=lambda: [state.set_style('italic'), self.root.destroy()]).pack(side="left", padx=2)
        Button(self, text="X", command=lambda: [state.set_ch(True), self.root.destroy()], bg="red", fg="white").pack(side="left", padx=4)

class FloatingCircle(tk.Canvas):
    def __init__(self, parent, sidebar):
        super().__init__(parent, width=50, height=50, bg="pink", highlightthickness=0)
        self.sidebar = sidebar
        self.circle = self.create_oval(5, 5, 45, 45, fill="blue")

        screen_w = self.winfo_screenwidth()
        x = screen_w // 2 - 25
        y = 0
        self.place(x=x, y=y)
        self.sidebar.place(x=x + 60, y=y, height=50)

        self.screen_w = screen_w
        self.bind("<ButtonPress-1>", self.start_drag)
        self.bind("<B1-Motion>", self.do_drag)
        self.drag_start_x = 0

    def start_drag(self, event):
        self.drag_start_x = event.x

    def do_drag(self, event):
        dx = event.x - self.drag_start_x
        x = self.winfo_x() + dx
        sidebar_width = self.sidebar.winfo_reqwidth()
        total_width = 50 + sidebar_width
        x = max(0, min(x, self.screen_w - total_width))
        y = 0
        self.place(x=x, y=y)
        self.sidebar.place(x=x + 60, y=y, height=50)

class NoteItUpApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.config(bg="pink")
        self.root.wm_attributes("-transparentcolor", "pink")

        # Windows API to keep non-focusable
        hwnd = ctypes.windll.user32.GetParent(self.root.winfo_id())
        GWL_EXSTYLE = -20
        WS_EX_NOACTIVATE = 0x08000000
        style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
        ctypes.windll.user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style | WS_EX_NOACTIVATE)

        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_w}x{screen_h}+0+0")

        self.sidebar = Sidebar(self.root, self.root)
        self.circle = FloatingCircle(self.root, self.sidebar)

    def run(self):
        self.root.mainloop()
