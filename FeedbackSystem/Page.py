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
        # Initialize UI widgets
        self.title = ""
        self.inputs = []      # List [str]           inputName
        self.fields = {}      # Dict <str:TKinput>   inputName : tkinter input field
        self.paragraphs = {}  # Dict <str:str>       paraTitle : paraContent
        self.dropdowns = {}   # Dict <str:List[str]> dropdownName : dropdown options
        self.buttons = {}     # Dict <str:lambda>    buttonName : action 


    def clear(self):
        # delete all up widgets
        for child in self.winfo_children():
            child.destroy()
        # put background image
        self.bg_label = tkinter.Label(self, image=self.controller.bg_image)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
 

    def goto(self, page):
        self.controller.goto(page)

    # secondary init method that is called moment before you goto this page
    def refresh(self):
        return

    def populate(self):
        # Clear old view
        self.clear()
        # Populate Title
        self.createTitle(self.title)
        # Populate Text Inputs
        for inp in self.inputs:
            self.createInput(inp)
        # Populate Paragraphs (if they are any)
        if self.paragraphs != {}:
            self.initParagraph()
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
        # Cache Input Field (so we can get the inputted value later)
        self.fields[inputName] = inputField


    # get the current value of an input field
    def getFieldValue(self, inputName):
        return self.fields[inputName].get()

    # get the current value of ALL input fields
    def getFieldValues(self):
        fieldDict = {}
        for name, tkField in self.fields.items():
            fieldValue = tkField.get()
            fieldDict[name] = fieldValue
        return fieldDict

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
        # Cache Input Field (so we can get the inputted value later)
        self.fields[dropName] = role_combobox


    def initParagraph(self):
        # Create Paragraph Frame
        paraFrame = tkinter.Frame(
            self,
            width=300,
            height=300
        )
        paraFrame.pack(
            expand=True,
            fill=tkinter.BOTH
        )

        # Paragraph Canvas
        self.paraCanvas = tkinter.Canvas(
            paraFrame,
            bg="#FFFFFF",
            width=300,
            height=300,
            scrollregion=(0,0,300,1000)
            )

        # Create Scroller
        scroller = tkinter.Scrollbar(
            paraFrame,
            orient=tkinter.VERTICAL
        )
        scroller.pack(
            side=tkinter.RIGHT,
            fill=tkinter.Y
        )
        scroller.config(command=self.paraCanvas.yview)

        # Paragraph Canvas
        self.paraCanvas.config(width=300,height=300)
        self.paraCanvas.pack(
            side=tkinter.LEFT,
            expand=True,
            fill=tkinter.BOTH
        )

    def createParagraph(self, paraTitle, paraContent):
        # Title
        tkinter.Label(
            self.paraCanvas,
            text=paraTitle,
            bg="#FAD7A0",
            font=("Arial", 10, "bold")
        ).pack()

        # Paragraph
        tkinter.Label(
            self.paraCanvas,
            text=paraContent,
            bg="#FAD7A0",
            wraplength=350,
            justify="left"
        ).pack()

    # check if any input field is left empty
    def anyFieldBlank(self):
        for tkInput in self.fields.values():
            if tkInput.get()=="":
                return True
        return False