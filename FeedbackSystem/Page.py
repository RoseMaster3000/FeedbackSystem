import tkinter
from tkinter import ttk
import os

# Shared Code for Every Page
class Page(tkinter.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        # UI constants
        self.x1 = 10
        self.x2 = 125
        self.y1 = 50
        self.bg_color = "#AED6F1"
        self.button_color = "#D5F5E3"
        self.button_width = 120
        # background image
        self.bg_label = tkinter.Label(self, image=controller.bg_image)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        # Initialize UI widgets
        self.title = ""
        self.inputs = []      # List [str]           inputName
        self.values = {}      # Dict <str:TKinput>   inputName : tkinter input object
        self.paragraphs = {}  # Dict <str:str>       paraTitle : paraContent
        self.dropdowns = {}   # Dict <str:List[str]> dropdownName : dropdown options
        self.buttons = {}     # Dict <str:lambda>    buttonName : action 


    def clear(self):
        for child in self.winfo_children():
            if isinstance(child, tkinter.Canvas):
                child.destroy()


    def goto(self, page):
        self.controller.goto(page)


    def populate(self):
        # Populate Title
        self.createTitle(self.title)
        # Populate Text Inputs
        for inp in self.inputs:
            self.createInput(inp)
        # Populate Paragraphs
        for paraTitle, paraContent in self.paragraphs.items():
            self.createParagraph(paraTitle, paraContent)
        # Populate Dropdowns
        for dropName, dropOptions in self.dropdowns.items():
            self.createDropdown(dropName, dropOptions)
        # Populate Buttons
        for btnText, btnAction in self.buttons.items():
            self.createButton(btnText, btnAction)


    def createTitle(self, text):
        tkinter.Label(
            self,
            text=text,
            font=("Georgia", 18)
        ).pack()


    def createInput(self, inputName):
        iLabel = tkinter.Label( self, text=inputName.title())
        iLabel.pack()
        if "password" in inputName.lower():
            inputField = tkinter.Entry(self, show="*")
        else:
            inputField = tkinter.Entry(self)
        inputField.pack()
        # Cache Text Input (so we can get the inputted value later)
        self.values[inputName] = inputField


    def getInput(self, inputName):
        return self.values[inputName].get()


    def createButton(self, buttonText, buttonAction):
        btn = tkinter.Button(
            self,
            text=buttonText.title(),
            bg=self.button_color,
            command=buttonAction
        )
        btn.pack()


    def createDropdown(self, dropName, dropOptions):
        # Role Dropdown Menu
        role_label = tkinter.Label(self, text=dropName)
        role_label.pack()
        # Creating a Combobox for the dropdown
        role_combobox = ttk.Combobox(self, values=dropOptions)
        role_combobox.pack()
        role_combobox.set(f"Select {dropName}")
        # Cache Combobox (so we can get the inputted value later)
        self.values[dropName] = role_combobox

    def createParagraph(paraTitle, paraContent):
        # Title
        tkinter.Label(
            self,
            text=f"Student Answer #{i+1}:",
            bg="#FAD7A0",
            font=("Arial", 10, "bold")
        ).pack()

        # Paragraph
        tkinter.Label(self,
            text=paraContent,
            bg="#FAD7A0",
            wraplength=350,
            justify="left"
        )


    def anyInputBlank(self):
        for tkInput in self.values.values():
            if tkInput.get()=="":
                return True
        return False