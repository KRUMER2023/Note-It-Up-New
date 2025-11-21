import tkinter as tk
from tkinter import Button, Canvas, PhotoImage
from pathlib import Path
import ctypes
import os

# Relative assets path for cross-system portability (adjust to your folder structure)
OUTPUT_PATH = Path(__file__).parent
ASSETS_PATH = OUTPUT_PATH / "assets" / "frame0"  # Example: place assets here

def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH / Path(path)

class NoteItUpApp:
    def __init__(self, app_data):

        self.root = tk.Tk()

         # Get screen dimensions for dynamic handling
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()  # Unused for now, but available
        
        # Fixed base dimensions of our ui as designed from tkinter
        self.BASE_WIDTH = 892
        self.BASE_HEIGHT = 70

        # Check for small screens and scale if needed (proportional resize)
        scale_factor = 1.0
        if screen_width < self.BASE_WIDTH:
            scale_factor = screen_width / self.BASE_WIDTH
            self.width = int(self.BASE_WIDTH * scale_factor)
            self.height = int(self.BASE_HEIGHT * scale_factor)
            print(f"[INFO] Screen width {screen_width} < {self.BASE_WIDTH}; scaling UI by {scale_factor:.2f}")
        else:
            self.width = self.BASE_WIDTH
            self.height = self.BASE_HEIGHT
        
        self.root.geometry(f"{self.width}x{self.height}")
        self.root.overrideredirect(True)
        # this attribute to make black clour transparent
        self.root.wm_attributes("-transparentcolor", "#000000")
        self.root.wm_attributes("-topmost", True)

        # Make window non-focusable (Windows-specific; add platform checks if needed)
        if 'win' in self.root.tk.call('tk', 'windowingsystem').lower():
            hwnd = ctypes.windll.user32.GetParent(self.root.winfo_id())
            GWL_EXSTYLE = -20
            WS_EX_NOACTIVATE = 0x08000000
            style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
            ctypes.windll.user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style | WS_EX_NOACTIVATE)

        # Create canvas with scaled dimensions
        # give canvas bg as black as for ensure that it must be transparent all the time
        self.canvas = Canvas(
            self.root,
            bg="#000000",
            height=self.height,
            width=self.width,
            bd=0,
            highlightthickness=0,
            relief="ridge"
        )
        self.canvas.place(x=0, y=0)

        # Load images (assume they scale with window; Tkinter handles basic resize)
        # Center gui bg called main circle while designing
        self.image_image_5 = PhotoImage(file=relative_to_assets("image_5.png"))
        self.image_5 = self.canvas.create_image(self.width / 2, self.height / 2, image=self.image_image_5)
    

        # Drag handle image
        # A small icon over the main center cirle bg also used for canvas drag option
        self.image_image_6 = PhotoImage(file=relative_to_assets("image_6.png"))
        self.image_6 = self.canvas.create_image(self.width / 2, self.height / 2, image=self.image_image_6)
        
        # Panel background images (scale positions if needed)
        #   right
        self.image_image_3 = PhotoImage(file=relative_to_assets("image_3.png"))
        self.image_3 = self.canvas.create_image(self.width * 667.0 / self.BASE_WIDTH, self.height / 2, image=self.image_image_3, state="hidden")
        self.image_image_4 = PhotoImage(file=relative_to_assets("image_4.png"))
        self.image_4 = self.canvas.create_image(self.width * 694.0 / self.BASE_WIDTH, self.height / 2, image=self.image_image_4, state="hidden")
        #   left
        self.image_image_1 = PhotoImage(file=relative_to_assets("image_1.png"))
        self.image_1 = self.canvas.create_image(self.width * 224.0 / self.BASE_WIDTH, self.height / 2, image=self.image_image_1, state="hidden")
        self.image_image_2 = PhotoImage(file=relative_to_assets("image_2.png"))
        self.image_2 = self.canvas.create_image(self.width * 198.0 / self.BASE_WIDTH, self.height / 2 - 0.5, image=self.image_image_2, state="hidden")
        self.canvas.tag_raise(self.image_6)

        # Toggle buttons (<, >) with scaled positions
        #   right >
        self.button_image_15 = PhotoImage(file=relative_to_assets("button_15.png"))
        self.button_15 = Button(
            self.root,
            image=self.button_image_15,
            borderwidth=0,
            highlightthickness=0,
            command=self.toggle_left_buttons,
            relief="flat"
        )
        self.button_15.place(x=self.width * 476 / self.BASE_WIDTH, y=self.height * 20 / self.BASE_HEIGHT, width=23 * scale_factor, height=30 * scale_factor)

        #   left <

        self.button_image_16 = PhotoImage(file=relative_to_assets("button_16.png"))
        self.button_16 = Button(
            self.root,
            image=self.button_image_16,
            borderwidth=0,
            highlightthickness=0,
            command=self.toggle_right_buttons,
            relief="flat"
        )
        self.button_16.place(x=self.width * 393 / self.BASE_WIDTH, y=self.height * 20 / self.BASE_HEIGHT, width=23 * scale_factor, height=30 * scale_factor)

        # -------------------------------------------------------------------------------
        # Right buttons (styles and exit) with scaled positions
        # -------------------------------------------------------------------------------

        # Exit Button to Exit application
        self.button_image_8 = PhotoImage(file=relative_to_assets("button_8.png"))
        self.button_8 = Button(
            self.root,
            image=self.button_image_8,
            borderwidth=0,
            highlightthickness=0,
            command=lambda: self.state_saver(app_data, "Exit"),
            # command=lambda:print("Exit"),
            relief="flat"
        )

        # add bullet button
        self.button_image_9 = PhotoImage(file=relative_to_assets("button_9.png"))
        self.button_9 = Button(
            self.root,
            image=self.button_image_9,
            borderwidth=0,
            highlightthickness=0,
            command=lambda: self.state_saver(app_data, 'bullet'),
            # command=lambda:print("Bullet"),
            relief="flat"
            # bg="#D9D9D9"
        )

        # add h2 button
        self.button_image_10 = PhotoImage(file=relative_to_assets("button_10.png"))
        self.button_10 = Button(
            self.root,
            image=self.button_image_10,
            borderwidth=0,
            highlightthickness=0,
            command=lambda: self.state_saver(app_data, 'h2'),
            # command=lambda:print("h2"),
            relief="flat"
        )

        # add h3 button 
        self.button_image_11 = PhotoImage(file=relative_to_assets("button_11.png"))
        self.button_11 = Button(
            self.root,
            image=self.button_image_11,
            borderwidth=0,
            highlightthickness=0,
            command=lambda: self.state_saver(app_data, 'h1'),
            # command=lambda:print("h1"),
            relief="flat"
        )

        # add bold button
        self.button_image_12 = PhotoImage(file=relative_to_assets("button_12.png"))
        self.button_12 = Button(
            self.root,
            image=self.button_image_12,
            borderwidth=0,
            highlightthickness=0,
            # command=lambda: self.state_saver(app_data, 'h1'),
            command=lambda:print("bold"),
            relief="flat"
        )

        # add italic button
        self.button_image_13 = PhotoImage(file=relative_to_assets("button_13.png"))
        self.button_13 = Button(
            self.root,
            image=self.button_image_13,
            borderwidth=0,
            highlightthickness=0,
            command=lambda: self.state_saver(app_data, 'italic'),
            # command=lambda:print("italic"),
            relief="flat"
        )
        
        # add normal text button
        self.button_image_14 = PhotoImage(file=relative_to_assets("button_14.png"))
        self.button_14 = Button(
            self.root,
            image=self.button_image_14,
            borderwidth=0,
            highlightthickness=0,
            command=lambda: self.state_saver(app_data, 'normal'),
            # command=lambda:print("text"),
            relief="flat"
        )

        # -------------------------------------------------------------------------------
        # Left buttons  with scaled positions
        # -------------------------------------------------------------------------------

        # open current note folder button
        self.button_image_7 = PhotoImage(file=relative_to_assets("button_7.png"))
        self.button_7 = Button(
            self.root,
            image=self.button_image_7,
            borderwidth=0,
            highlightthickness=0,
            command=lambda: self.open_folder(app_data.get_folder_path()),
            # command=lambda:print("Folder"),
            relief="flat"
            # bg="#D9D9D9"
        )

        # open current note
        self.button_image_6 = PhotoImage(file=relative_to_assets("button_6.png"))
        self.button_6 = Button(
            self.root,
            image=self.button_image_6,
            borderwidth=0,
            highlightthickness=0,
            command=lambda: self.open_file(app_data.get_folder_path() + "/" + app_data.get_file_name()),
            # command=lambda:print("File"),
            relief="flat"
        )

        # chatbot button
        self.button_image_5 = PhotoImage(file=relative_to_assets("button_5.png"))
        self.button_5 = Button(
            self.root,
            image=self.button_image_5,
            borderwidth=0,
            highlightthickness=0,
            # command=lambda: self.state_saver(app_data, ''),
            command=lambda:print("ChatBot"),
            relief="flat"
        )

        # text summerizer button
        self.button_image_4 = PhotoImage(file=relative_to_assets("button_4.png"))
        self.button_4 = Button(
            self.root,
            image=self.button_image_4,
            borderwidth=0,
            highlightthickness=0,
            # command=lambda: self.state_saver(app_data, ''),
            command=lambda:print("Summerizer"),
            relief="flat"
        )

        # Translator button
        self.button_image_3 = PhotoImage(file=relative_to_assets("button_3.png"))
        self.button_3 = Button(
            self.root,
            image=self.button_image_3,
            borderwidth=0,
            highlightthickness=0,
            # command=lambda: self.state_saver(app_data, ''),
            command=lambda:print("Translater"),
            relief="flat"
        )

        # selected text web search button
        self.button_image_2 = PhotoImage(file=relative_to_assets("button_2.png"))
        self.button_2 = Button(
            self.root,
            image=self.button_image_2,
            borderwidth=0,
            highlightthickness=0,
            # command=lambda: self.state_saver(app_data, ''),
            command=lambda:print("Search"),
            relief="flat"
        )
        
        # selected text youtube button
        self.button_image_1 = PhotoImage(file=relative_to_assets("button_1.png"))
        self.button_1 = Button(
            self.root,
            image=self.button_image_1,
            borderwidth=0,
            highlightthickness=0,
            command=lambda: self.state_saver(app_data, 'YT'),
            # command=lambda:print("YT"),
            relief="flat"
        )

        # -------------------------------------------------------------------------------
        # Drag setup
        # -------------------------------------------------------------------------------        
        self.IMAGE_2_X = self.width / 2  # Dynamic center
        self.FULL_WIDTH = self.width
        self.canvas.tag_bind(self.image_6, "<ButtonPress-1>", self.start_drag)
        self.canvas.tag_bind(self.image_6, "<B1-Motion>", self.do_drag)

        # Initial center-top position
        x = (screen_width - self.width) // 2
        self.root.geometry(f"+{x}+0")


    # -------------------------------------------------------------------------------
    # toggle left panel buttons
    # -------------------------------------------------------------------------------

    def toggle_left_buttons(self):
        scale_factor = self.width / self.BASE_WIDTH
        if self.button_8.winfo_ismapped():
            self.button_15.config(image=self.button_image_15)
            self.button_8.place_forget()
            self.button_9.place_forget()
            self.button_10.place_forget()
            self.button_11.place_forget()
            self.button_12.place_forget()
            self.button_13.place_forget()
            self.button_14.place_forget()
            self.canvas.itemconfigure(self.image_3, state="hidden")
            self.canvas.itemconfigure(self.image_4, state="hidden")
        else:
            self.button_15.config(image=self.button_image_16)
            self.canvas.itemconfigure(self.image_3, state="normal")
            self.canvas.itemconfigure(self.image_4, state="normal")
            self.button_8.place(x=835.0 * scale_factor, y=12 * scale_factor, width=42* scale_factor, height=46 * scale_factor)
            self.button_9.place(x=781.0 * scale_factor, y=12 * scale_factor, width=42* scale_factor, height=46 * scale_factor)
            self.button_10.place(x=727.0 * scale_factor, y=12 * scale_factor, width=42 * scale_factor, height=46 * scale_factor)
            self.button_11.place(x=673.0 * scale_factor, y=12 * scale_factor, width=42 * scale_factor, height=46 * scale_factor)
            self.button_12.place(x=619.0 * scale_factor, y=12 * scale_factor, width=42 * scale_factor, height=46 * scale_factor)
            self.button_13.place(x=565.0 * scale_factor, y=12 * scale_factor, width=42 * scale_factor, height=46 * scale_factor)
            self.button_14.place(x=511.0 * scale_factor, y=12 * scale_factor, width=42 * scale_factor, height=46 * scale_factor)
            
    # -------------------------------------------------------------------------------
    # toggle right panel buttons
    # -------------------------------------------------------------------------------

    def toggle_right_buttons(self):
        scale_factor = self.width / self.BASE_WIDTH
        if self.button_7.winfo_ismapped():
            self.button_16.config(image=self.button_image_16)
            self.button_7.place_forget()
            self.button_6.place_forget()
            self.button_5.place_forget()
            self.button_4.place_forget()
            self.button_3.place_forget()
            self.button_2.place_forget()
            self.button_1.place_forget()
            self.canvas.itemconfigure(self.image_1, state="hidden")
            self.canvas.itemconfigure(self.image_2, state="hidden")
        else:
            self.button_16.config(image=self.button_image_15)
            self.canvas.itemconfigure(self.image_1, state="normal")
            self.canvas.itemconfigure(self.image_2, state="normal")
            self.button_7.place(x=15.0* scale_factor, y=12 * scale_factor, width=42 * scale_factor, height=46 * scale_factor)
            self.button_6.place(x=69.0* scale_factor, y=12 * scale_factor, width=42 * scale_factor, height=46 * scale_factor)
            self.button_5.place(x=123.0 * scale_factor, y=12 * scale_factor, width=42 * scale_factor, height=46 * scale_factor)
            self.button_4.place(x=177.0 * scale_factor, y=12 * scale_factor, width=42 * scale_factor, height=46 * scale_factor)
            self.button_3.place(x=231.0 * scale_factor, y=12 * scale_factor, width=42 * scale_factor, height=46 * scale_factor)
            self.button_2.place(x=285.0 * scale_factor, y=12 * scale_factor, width=42 * scale_factor, height=46 * scale_factor)
            self.button_1.place(x=339.0 * scale_factor, y=12 * scale_factor, width=42 * scale_factor, height=46 * scale_factor)
    
    # -------------------------------------------------------------------------------
    # Method that help to save the current pressed button and save it to do all tasks
    # -------------------------------------------------------------------------------
    def state_saver(self,app_data, state):
        app_data.set_style(state)
        self.root.destroy()

    # -------------------------------------------------------------------------------
    # Method for opening the present note folder
    # -------------------------------------------------------------------------------
    def open_folder(self, folder_path):
        """Open the folder containing the current notes DOCX."""
        
        if folder_path and os.path.exists(folder_path):
            if os.path.exists(folder_path):
                os.startfile(folder_path)  # Opens folder in default file explorer (Windows)
            else:
                tk.messagebox.showwarning("Folder Error", "Notes folder not found!")
        else:
            tk.messagebox.showwarning("No File", "No notes file currently open!")

    # -------------------------------------------------------------------------------
    # Method for opening the present note file
    # -------------------------------------------------------------------------------
    def open_file(self, file_path):
        if file_path and os.path.exists(file_path):
            os.startfile(file_path)
        else:
            tk.messagebox.showwarning("No File", "No notes file currently open!")

    # -------------------------------------------------------------------------------
    # method to get the low x axis width
    # -------------------------------------------------------------------------------
    def get_min_x(self, left_panel_visible):
        if left_panel_visible:
            return 0
        else:
            return -self.IMAGE_2_X

    # -------------------------------------------------------------------------------
    # method to get the max x axis width
    # -------------------------------------------------------------------------------
    def get_max_x(self, right_panel_visible):
        screen_width = self.root.winfo_screenwidth()
        if right_panel_visible:
            return screen_width - self.FULL_WIDTH
        else:
            return screen_width - self.IMAGE_2_X

    # -------------------------------------------------------------------------------
    # Methods to initialize the Drag of ui or can say canvas
    # -------------------------------------------------------------------------------
    def start_drag(self, event):
        self.root.drag_start_x = event.x_root - self.root.winfo_x()

    def do_drag(self, event):
        x = event.x_root - self.root.drag_start_x
        left_panel_visible = self.button_9.winfo_ismapped()
        right_panel_visible = self.button_3.winfo_ismapped()
        min_x = self.get_min_x(left_panel_visible)
        max_x = self.get_max_x(right_panel_visible)
        x = max(min_x, min(x, max_x))
        self.root.geometry(f"+{int(x)}+0")

    # -------------------------------------------------------------------------------
    # Method to Run The UI
    # -------------------------------------------------------------------------------
    def run(self):
        self.root.mainloop()
