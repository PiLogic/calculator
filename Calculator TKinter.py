
from tkinter import *
from tkinter import ttk
import random

class Mouse:

    def __init__(self, Name): # Constructor

        self.root = Tk()
                          #Width #Height
        self.root.geometry('500x650')

        self.TextToggle = True

        self.root.title(Name)

        self.root.config(background = '#118888')

        self.Result = ''

        self.FirstHalfStatus = True

        self.FirstHalf = ''

        self.SecondHalf = ''

        self.Final = ''

        self.First = True

        self.CreateObjects()
    
        self.root.mainloop()

    def CreateObjects(self):

        Base = Frame(self.root,
                       width = 400,
                       height = 550)
        Base.place(x=50, y = 50)

        Answer = Frame(Base,
                       width = 350,
                       height = 50,
                       bg = 'Grey')
        Answer.place(x=25, y = 25)

        Buttons = Frame(Base,
                       width = 350,
                       height = 425,
                       bg = 'Grey')
        Buttons.place(x=25, y = 100)

        self.AnswerText = Label(Answer,
                       text = 'Calculation Here',
                       bg = 'Grey',
                       fg = 'White',
                       font = ('Quicksand', 20))
        self.AnswerText.place(x = 25, y = 5)

        Button1 = Button(Buttons,
                         text = '1',
                         font = ('Quicksand'),
                         fg = 'White',
                         bg = 'Grey',
                         command = lambda : self.ButtonPress('1'),
                         width = '3',
                         height = '2')
        Button1.place(x = 30, y = 30)

        Button2 = Button(Buttons,
                         text = '2',
                         font = ('Quicksand'),
                         fg = 'White',
                         bg = 'Grey',
                         command = lambda : self.ButtonPress('2'),
                         width = '3',
                         height = '2')
        Button2.place(x = 100, y = 30)

        Button3 = Button(Buttons,
                         text = '3',
                         font = ('Quicksand'),
                         fg = 'White',
                         bg = 'Grey',
                         command = lambda : self.ButtonPress('3'),
                         width = '3',
                         height = '2')
        Button3.place(x = 170, y = 30)

        ButtonPlus = Button(Buttons,
                         text = '+',
                         font = ('Quicksand'),
                         fg = 'White',
                         bg = 'Grey',
                         command = lambda : self.ButtonPress('+'),
                         width = '5',
                         height = '2')
        ButtonPlus.place(x = 240, y = 30)

        Button4 = Button(Buttons,
                         text = '4',
                         font = ('Quicksand'),
                         fg = 'White',
                         bg = 'Grey',
                         command = lambda : self.ButtonPress('4'),
                         width = '3',
                         height = '2')
        Button4.place(x = 30, y = 110)

        Button5 = Button(Buttons,
                         text = '5',
                         font = ('Quicksand'),
                         fg = 'White',
                         bg = 'Grey',
                         command = lambda : self.ButtonPress('5'),
                         width = '3',
                         height = '2')
        Button5.place(x = 100, y = 110)

        Button6 = Button(Buttons,
                         text = '6',
                         font = ('Quicksand'),
                         fg = 'White',
                         bg = 'Grey',
                         command = lambda : self.ButtonPress('6'),
                         width = '3',
                         height = '2')
        Button6.place(x = 170, y = 110)

        ButtonMinus = Button(Buttons,
                         text = '-',
                         font = ('Quicksand'),
                         fg = 'White',
                         bg = 'Grey',
                         command = lambda : self.ButtonPress('-'),
                         width = '5',
                         height = '2')
        ButtonMinus.place(x = 240, y = 110)

        Button7 = Button(Buttons,
                         text = '7',
                         font = ('Quicksand'),
                         fg = 'White',
                         bg = 'Grey',
                         command = lambda : self.ButtonPress('7'),
                         width = '3',
                         height = '2')
        Button7.place(x = 30, y = 190)

        Button8 = Button(Buttons,
                         text = '8',
                         font = ('Quicksand'),
                         fg = 'White',
                         bg = 'Grey',
                         command = lambda : self.ButtonPress('8'),
                         width = '3',
                         height = '2')
        Button8.place(x = 100, y = 190)

        Button9 = Button(Buttons,
                         text = '9',
                         font = ('Quicksand'),
                         fg = 'White',
                         bg = 'Grey',
                         command = lambda : self.ButtonPress('9'),
                         width = '3',
                         height = '2')
        Button9.place(x = 170, y = 190)

        ButtonTimes = Button(Buttons,
                         text = '*',
                         font = ('Quicksand'),
                         fg = 'White',
                         bg = 'Grey',
                         command = lambda : self.ButtonPress('*'),
                         width = '5',
                         height = '2')
        ButtonTimes.place(x = 240, y = 190)

        Button0 = Button(Buttons,
                         text = '0',
                         font = ('Quicksand'),
                         fg = 'White',
                         bg = 'Grey',
                         command = lambda : self.ButtonPress('0'),
                         width = '3',
                         height = '2')
        Button0.place(x = 30, y = 270)

        ButtonEqual = Button(Buttons,
                         text = '=',
                         font = ('Quicksand'),
                         fg = 'White',
                         bg = 'Grey',
                         command = self.Answer,
                         width = '10',
                         height = '2')
        ButtonEqual.place(x = 100, y = 270)

        ButtonDivide = Button(Buttons,
                         text = '/',
                         font = ('Quicksand'),
                         fg = 'White',
                         bg = 'Grey',
                         command = lambda : self.ButtonPress('/'),
                         width = '5',
                         height = '2')
        ButtonDivide.place(x = 240, y = 270)

        ButtonClear = Button(Buttons,
                         text = 'Clear',
                         font = ('Quicksand'),
                         fg = 'White',
                         bg = 'Grey',
                         command = lambda : self.ButtonPress(' '),
                         width = '26',
                         height = '2')
        ButtonClear.place(x = 30, y = 350)

    def ButtonPress(self, text):
        if text == ' ':
            self.AnswerText.config(text = '')
            self.FirstHalfStatus = True
            self.FirstHalf = ''
            self.SecondHalf = ''
            self.Result = ''
            self.First = True
            self.AnswerText.config(text = 'Calculation Here')
            self.Final = ''
        else:
                
            if text != '/' and text != '*' and text != '+' and text != '-':
                if self.FirstHalfStatus == True:
                    self.FirstHalf = self.FirstHalf + text
                else:
                    self.SecondHalf = self.SecondHalf + text
                self.Result = self.Result+text
                self.AnswerText.config(text = self.Result)
            elif self.FirstHalf != '' and self.Result[-1] != ' ':
                if text == '/' or text == '*' or text == '+' or text == '-':
                    if self.Final != 'Div by 0 Error':
                        if self.First:
                            if self.FirstHalfStatus == False:
                                self.Calculate()
                                self.FirstHalf = self.Final
                                self.SecondHalf = ''
                                self.Result = str(self.FirstHalf)
                            self.Operator = text
                            self.FirstHalfStatus = False
                            self.Result = self.Result+' '+text+' '
                        else:                    
                            self.FirstHalf = str(self.Final)
                            self.SecondHalf = ''
                            self.FirstHalfStatus = False
                            self.Operator = text
                            self.Result = self.FirstHalf +' '+ self.Operator + ' '
                            self.First = True
                    else:
                        self.AnswerText.config(text = '')
                        self.FirstHalfStatus = True
                        self.FirstHalf = ''
                        self.SecondHalf = ''
                        self.Result = ''
                        self.First = True
                        self.AnswerText.config(text = 'Calculation Here')
                        self.Final = ''
                self.AnswerText.config(text = self.Result)
        
                
    def Calculate(self):
        if self.Operator == '+':
            try:
                self.Final = int(self.FirstHalf) + int(self.SecondHalf)
            except:
                self.Final = float(self.FirstHalf) + float(self.SecondHalf)
        elif self.Operator == '-':
            try:
                self.Final = int(self.FirstHalf) - int(self.SecondHalf)
            except:
                self.Final = float(self.FirstHalf) - float(self.SecondHalf)
        elif self.Operator == '*':
            try:
                self.Final = int(self.FirstHalf) * int(self.SecondHalf)
            except:
                self.Final = float(self.FirstHalf) * float(self.SecondHalf)
        else:
            if self.SecondHalf != '0':
                try:
                    self.Final = int(self.FirstHalf) / int(self.SecondHalf)
                except:
                    self.Final = float(self.FirstHalf) / float(self.SecondHalf)
            else:
                self.Final = 'Div by 0 Error'
        if self.Final != 'Div by 0 Error':
            self.Final = round(self.Final, 2)
    
    def Answer(self):
        if self.SecondHalf != '' and '=' not in self.Result:
            self.Calculate()
            self.First = False
            self.ButtonPress(' = '+str(self.Final))
        


m = Mouse('Calculator')
