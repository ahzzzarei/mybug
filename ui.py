from tkinter import *
THEME_COLOR = "#375362"

class QuizInterface:
    def __init__(self):
        self.window = Tk()
        self.window.title("Quizzler")
        self.window.config(padx=20, pady=20, bg=THEME_COLOR)
        
        self.canvas = Canvas(width=300, height=250, bg="white")
        #self.quiz_text = self.canvas.create_text(text="question", fg=THEME_COLOR, font=("Ariel", 40, "italic"))#("Arial", 20, "italic"))
        self.canvas.grid(padx=20, pady=20, row=1, column=0, columnspan=2)

        self.score_label = Label(text='Score:0', fg="white")
        self.score_label.grid(row=0, column=1)

        self.check_mark = PhotoImage(file="./images/true.png")
        self.true_button = Button(image=self.check_mark, highlightthickness=0)
        self.true_button.grid(row=2, column=0)
        self.cross_mark = PhotoImage(file="./images/false.png")
        self.false_button = Button(image=self.cross_mark, highlightthickness=0)
        self.false_button.grid(row=2, column=1)

        self.window.mainloop()
