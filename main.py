from tkinter import *
from tkinter import ttk

cinza="#202020"
preto="#0C0000"

janela = Tk()
janela.title("Calculadora")
janela.geometry("350x450")
janela.config(bg=preto)

result_var=StringVar()
result_var.set("0")
expressao=""

def clicar(valor):
    global expressao
    if result_var.get()=="0" and valor not in ["+","-","X","/"]:
        expressao = valor
    else:
        expressao += valor
    result_var.set(expressao)

def limpar():
    global expressao
    expressao = ""
    result_var.set("0")

def calcular():
    global expressao
    try:
        resultado= str(eval(expressao.replace("X","*")))
        result_var.set(resultado)
        expressao = resultado
    except:
        result_var.set("Erro")
        expressao = ""

frame_display = Frame(janela, width=350, height=160, bg=preto)
frame_display.grid(row=0, column=0)

frame_digito =Frame(janela, width=350, height=290, bg=cinza)
frame_digito.grid(row=1, column=0)

label_display=Label(frame_display, textvariable=result_var, fg="#FFFFFF", font=("Segoe UI", 32), anchor="e", bg=cinza)
label_display.place(x=0, y=0, width=350, height=180)

largura_b = 80
altura_b = 50

b_1 = Button(frame_digito, command=limpar, text="C", bg="#FF0000", fg="#FFFFFF", activebackground="#990000", font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_1.place(x=2, y=2, width=170, height=50)

b_2 = Button(frame_digito, command=lambda: clicar("%"), text="%", bg="#D8250E", fg="#FFFFFF", activebackground="#4A4A4A")
b_2.place(x=180, y=2, width=largura_b, height=altura_b)

b_4 = Button(frame_digito, command=lambda: clicar("/"), text="/", bg="#D8250E", fg="#FFFFFF", activebackground="#4A4A4A")
b_4.place(x=270, y=2, width=largura_b, height=altura_b)

b_5 = Button(frame_digito, text="7", command=lambda: clicar("7"),  bg="#292828", fg="#FFFFFF",activebackground="#3F3F3F")
b_5.place(x=2, y=55, width=largura_b, height=altura_b)

b_6 = Button(frame_digito, text="8", command=lambda: clicar("8"),  bg="#292828", fg="#FFFFFF",activebackground="#3F3F3F")
b_6.place(x=90, y=55, width=largura_b, height=altura_b)

b_7 = Button(frame_digito,command=lambda: clicar("9"), text="9",  bg="#292828", fg="#FFFFFF",activebackground="#3F3F3F")
b_7.place(x=180, y=55, width=largura_b, height=altura_b)

b_8 = Button(frame_digito, text="X", command=lambda: clicar("X"), bg="#D8250E", fg="#FFFFFF", activebackground="#4A4A4A")
b_8.place(x=270, y=55, width=largura_b, height=altura_b)

b_9 = Button(frame_digito, text="4", command=lambda: clicar("4"),  bg="#292828", fg="#FFFFFF",activebackground="#3F3F3F")
b_9.place(x=2, y=110, width=largura_b, height=altura_b)

b_10 = Button(frame_digito,command=lambda: clicar("5"), text="5",  bg="#292828", fg="#FFFFFF",activebackground="#3F3F3F")
b_10.place(x=90, y=110, width=largura_b, height=altura_b)

b_11 = Button(frame_digito, text="6", command=lambda: clicar("6"),  bg="#292828", fg="#FFFFFF",activebackground="#3F3F3F")
b_11.place(x=180, y=110, width=largura_b, height=altura_b)

b_12 = Button(frame_digito, text="-", command=lambda: clicar("-"), bg="#D8250E", fg="#FFFFFF", activebackground="#4A4A4A")
b_12.place(x=270, y=110, width=largura_b, height=altura_b)

b_13 = Button(frame_digito, text="1", command=lambda: clicar("1"),  bg="#292828", fg="#FFFFFF",activebackground="#3F3F3F")
b_13.place(x=2, y=165, width=largura_b, height=altura_b)

b_14 = Button(frame_digito, text="2", command=lambda: clicar("2"), bg="#292828", fg="#FFFFFF",activebackground="#3F3F3F")
b_14.place(x=90, y=165, width=largura_b, height=altura_b)

b_15 = Button(frame_digito, text="3", command=lambda: clicar("3"),  bg="#292828", fg="#FFFFFF",activebackground="#3F3F3F")
b_15.place(x=180, y=165, width=largura_b, height=altura_b)

b_16 = Button(frame_digito, text="+", command=lambda: clicar("+"), bg="#D8250E", fg="#FFFFFF", activebackground="#4A4A4A")
b_16.place(x=270, y=165, width=largura_b, height=altura_b)

b_17 = Button(frame_digito, text="0", command=lambda: clicar("0"), bg="#292828", fg="#FFFFFF", activebackground="#3F3F3F")
b_17.place(x=2, y=220, width=170, height=50)

b_18 = Button(frame_digito, text=",", command=lambda: clicar(","), bg="#292828", fg="#FFFFFF", activebackground="#3F3F3F")
b_18.place(x=180, y=220, width=largura_b, height=altura_b)

b_20 = Button(frame_digito, text="=", command=lambda: calcular(), bg="#3399FF", fg="#000000",activebackground="#4DA6FF", font=('Ivy 13 bold'), relief=RAISED, overrelief=RIDGE)
b_20.place(x=270, y=220, width=largura_b, height=altura_b)

janela.mainloop()