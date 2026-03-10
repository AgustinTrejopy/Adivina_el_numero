import random

def adivina_el_numero():
    print("""\n|--------------------------------------|
|Bienvenido al juego ADIVINA EL NUMERO|
--------------------------------------
    
Intenta adivinar que numero penso la maquina""")
    valor_numero = random.randint(0, 50)
    intentos = 0

    while True:
        intentos += 1
        try:
            usuario = int(input("\nIngrese un numero del 1 al 50: "))
            int_usuario = int(usuario)
            if int_usuario > 50:
                print("\nERROR!!! \n\nEL MAXIMO ES 50")
            elif int_usuario > valor_numero:
                print("\nCASI, PROBA CON UN POCO MENOS!!!")
            elif int_usuario < valor_numero:
                print("\nCASI, PROBA CON UN POCO MAS!!!")
            elif valor_numero == int_usuario:
                print(f"\nFELICITACIONES\nGANASTE EL JUEGO!!! \n\nTus intentos fueron {intentos}\n")
                break
        except ValueError:
            print("\nERROR!!!\n\nINGRESE LOS DATOS CORRECTAMENTE")
        
adivina_el_numero()