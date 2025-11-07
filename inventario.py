#aqui nos encargamos de que el ciclo se mantenga activo con el continuar = true
continuar = True
#aqui pedimos al cliete el nombre del producto, puede ser letras o numeros
nombre = input("ingrese el nombre del producto: ")

#este ciclo se encarga de mantener el cilco corriendo si es que el dato ingresado no coincide con un valor numerico tipo float, si se ingresa un dato correcto, el ciclo se detiene y pasa al siguiente campo de informacion
while continuar:
    try:
        #aqui pedimos al cliente el valor del producto en numeros 
        precio = float(input("ingresa precio del producto: "))
        if precio >= 0:
            break
        else:
            #aqui es donde se activa la otra parte del ciclo si es que en la primer solicitud no se ingreso un dato valido
            print("debes ingresar un precio positivo!! ")
    except ValueError:
        print("ingrese un precio valido!")
#este ciclo se encarga de realizar la misma funcion de repetir el mensaje en caso de que el dato sea invalido pero en este el dato a ingresar debe ser convertido a entero entero
while continuar:
    try:
        cantidad = int(input("ingresa cantidad del producto: "))
        if cantidad >= 0:
            break
        else:
            print("debes ingresar una cantidad positiva")
    except ValueError:
        print("Ingresa un dato valido por favor")
#en este apartado hacemos el calculo de cuantos productos van a ingresar muliplicado por su costo y el resultado seria el costo totoal
costo_total = precio * cantidad
#en este print nos encargamos de confirmarle al cliente acerca de los datos que acaba de registrar, como el nombre del producto,cantidad y precio y el resultado se muestra al poner el nombre de las variables entre llaves para que se puedan encontrar en la parte de  arriba del codigo
print(f"producto:{nombre}, precio {precio}, cantidad {cantidad}, valor total producto ingresado: {costo_total} ")