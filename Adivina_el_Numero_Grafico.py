from tkinter import *
import random

root = Tk()
root.geometry("400x150")
root.title("Adivina el Numero")

valor_numero = random.randint(0, 50)
intentos = 0

def adivina_numero():

    valor_entrada = entrada_1.get()
    valor_entrada_int = int(valor_entrada)

    if valor_entrada_int > 50:
        advertencia_1 = Label(root,
                              text="ERROR!!! el maximo es 50").grid(row=3, column=1)
        
    elif valor_entrada_int > valor_numero:
        advertencia_2 = Label(root,
                              text="      PRUEBA con menos         ").grid(row=3, column=1)

    elif valor_entrada_int < valor_numero:
        advertencia_2 = Label(root,
                              text="        PRUEBA con mas       ").grid(row=3, column=1)

    elif valor_entrada_int == valor_numero:
        ventana_nueva = Toplevel()
        ventana_nueva.config(background="red")
        felicitaciones = Label(ventana_nueva,
                               text="FELICITACIONES!!!!",
                               bg="red",
                               fg="yellow").pack()
        estadistica_1 = Label(ventana_nueva,
                              text=f"EL NUMERO CORRECTO ERA {valor_numero}").pack()
    borrar_entrada = entrada_1.delete(0, END)

titulo_1 = Label(root,
                 text="Adivina el numero",
                 font=("Courier"),
                 bg="purple",
                 fg="White").grid(row=0, column=1)

etiqueta_1 = Label(root,
                   text="Ingrese un numero:").grid(row=1, column=0)

entrada_1 = Entry(root)
entrada_1.grid(row=1, column=1)

boton_1 = Button(root,
                 text="Enviar",
                 bg="red",
                 fg="white",
                 borderwidth=2,
                 border=2,
                 command=adivina_numero).grid(row=2, column=1)

mainloop()