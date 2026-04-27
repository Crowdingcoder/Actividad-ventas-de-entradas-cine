import os
os.system("cls")

#constantes
DESCUENTO_NINO = 0.50 #Menores de 12 años
DESCUENTO_ADULTO_MAYOR = 0.30 #60 años o más
DESCUENTO_MARTES = 0.20
RECARGO_FIN_SEMANA = 0.15
IVA = 0.19
dias_funcion = ["lunes","martes","viernes","sabado","domingo"]
try:
    print("Bienvenido al programicine")
    
    #Datos a ingresar
    nombre = input("Ingrese su nombre:\n")
    edad = int(input("Ingrese su edad:\n"))
    while edad <=0:
        edad = int(input("Ingrese una edad valida:\n"))
    cantidad = int(input("Ingrese cantidad de entradas:\n"))
    while cantidad <= 0:
        cantidad = int(input("Ingrese una cantidad de entradas validas:\n"))
    precio = float(input("Ingrese precio entrada:\n"))
    while precio <= 0:
        precio = float(input("Ingrese un precio valido"))
    dia_semana = input("Dias disponibles para la funcion: lunes, martes, viernes, sabado y domingo.\nIngrese dia de la funcion:\n").lower()
    while dia_semana not in dias_funcion:
        dia_semana = input("El dato ingresado no es correcto o el dia no tiene funcion.\nIngrese dia de la funcion:\n").lower()
    
    #calculos
    subtotal = cantidad * precio
    #descuentos
    if edad <= 12:
        descuento_edad = subtotal * DESCUENTO_NINO
    elif edad >= 60:
        descuento_edad = subtotal * DESCUENTO_ADULTO_MAYOR
    else:
        descuento_edad = subtotal * 0
    
    if dia_semana == "sabado" or dia_semana == "domingo":
        recargo_semana = subtotal * RECARGO_FIN_SEMANA
    else:
        recargo_semana = subtotal * 0
    
    if dia_semana == "martes":
        descuento_semana = subtotal * DESCUENTO_MARTES
    else:
        descuento_semana = subtotal * 0
    
    #Calculos2 electric bogaloo
    subtotal_descuentos = subtotal - descuento_edad - descuento_semana + recargo_semana
    subtotal_iva= subtotal_descuentos * IVA
    total_final = subtotal_descuentos + subtotal_iva
    
    #prints
    os.system("cls")
    print(f"Nombre cliente:{nombre}")
    print(f"Edad:{edad}")
    if edad >= 60:
        print("Tipo cliente: Adulto mayor")
    elif edad <= 12:
        print("Tipo cliente: Niño")
    else:
        print("Tipo cliente: Adulto")
    print(f"Total a pagar:{round(total_final,2)}")
    if total_final <= 10000:
        print("Calificacion de compra: Compra economica")
    elif total_final >= 10001 and total_final <= 30000:
        print("Calificacion de compra: Compra normal")
    else:
        print("Calificacion de compra: Compra alta")
    
    
except:
    print("Uno o más datos no son validos")










