import tkinter
import os
from PIL import Image, ImageTk

from FeedbackSystem.View.Login import Login
from FeedbackSystem.View.Register import Register
from FeedbackSystem.View.ResetPassword import ResetPassword
from FeedbackSystem.View.FeedbackGive import FeedbackGive



class App(tkinter.Tk):
    def __init__(self):
        # Create Tkinter Window
        super().__init__()
        self.title("Faculty Feedback Management System")
        self.geometry("500x600")
        container = tkinter.Frame(self)
        container.pack(fill="both", expand=True)

        # Load bacckground Image
        module_dir = os.path.dirname(__file__)
        image_path = os.path.join(module_dir, 'Assets', 'logo.png')
        self.background_image = Image.open(image_path)
        self.background_image = self.background_image.resize((500, 600), Image.Resampling.LANCZOS)
        self.bg_image = ImageTk.PhotoImage(self.background_image)

        # Initialize Pages
        self.pages = {}
        for page in (Login, Register, ResetPassword, FeedbackGive):
            frame = page(container, self)
            pageName = str(page.__name__)
            self.pages[pageName] = frame
            frame.grid(row=1, column=1, sticky="nsew")
  
        # Start On Login Page
        self.goto("Login")


    # Page Jumping Function
    def goto(self, page):
        frame = self.pages[page]
        frame.tkraise()