opcion_valida = False  # Usamos una variable para controlar que el usuario elija una opcion correcta del menu

while not opcion_valida: # Usamos el While not repite el bucle hasta que se ingrese una opcion valida, se repite mientras la opcion es falsa.
    print("Hola, soy CineBot, tu asistente virtual del Cine Vision")
    print("Indicame cómo te puedo ayudar:\n\n1-Reserva\n2-Consultar cartelera\n3-Dejar una reseña")

    opcion = input("Ingresa la opción deseada: ")
    if opcion == "1" or opcion == "2" or opcion == "3": # validamos que la opcion del menu principal sea 1, 2 o 3
       opcion_valida = True  # si es valida, pasamos al siguiente bloque
    else:
        print("\nOpción incorrecta por favor marca una opción valida.\n")

    if opcion == "1":
        pelicula_valida = False  # Bucle interno para asegurar una película válida
        while not pelicula_valida:
            print("\nMenu de peliculas disponibles:\n\n1-The Matrix, 1999\n2-Intensamente, 2015\n3-Homo Argentum, 2025")
            pelicula = input("¿Qué pelicula queres ver?: ") # input para ingresar 

            if pelicula == "1" or pelicula == "2" or pelicula == "3":
               pelicula_valida = True  # Permite salir de este bucle y continuar
            else:
                print("\nOpción incorrecta, por favor marca una opción valida.\n\n")

        entrada_valida = False # Bucle interno para asegurar un tipo de entrada válido (2D, 3D O VIP)
        while not entrada_valida:
            print("\nSelecciona el tipo de entrada: \n")
            print("1- 2D $3500\n2- 3D $4500\n3- VIP $6000")
            tipo_de_entrada = input("Ingresa una opción: ")

            if tipo_de_entrada == "1" or tipo_de_entrada == "2" or tipo_de_entrada == "3":
                entrada_valida = True  # sale si es tipo de entrada es correcto
            else:
                print("\nOpción incorrecta, por favor marca una opción valida.")

        # guardamos los precios en un diccionario con los precios correspondientes
        precios = {"1": 3500, "2": 4500, "3": 6000}

        # Control de entradas para la cantidad de tikets (debe ser numerico y mayor a cero)
        cantidad_valida = False
        while not cantidad_valida: # Usamos el While not repite el bucle hasta que se ingrese una opcion valida, se repite mientras la opcion es falsa.
            cantidad = input("\n¿Cuántas entradas queres comprar?: ")
            if cantidad.isdigit() and int(cantidad) > 0: #.isdigit() verifica que el texto ingresado tenga solo numeros
                cantidad = int(cantidad) #conversion a entero para operaciones matematicas
                cantidad_valida = True
            else:
                print("\nTenes que ingresar un número mayor que 0.")
        nombres_asistentes = [] # lista para almacenar los nombres de los que asistenten al cine

        for i in range(cantidad): # Usamos el for i para iterar las personas que asisten. Es un bucle que recorre una secuencia que se repite tantas veces como entradas compro el usuario
            nombre = input(f"Ingresa el nombre de la persona {i+1}: ")  # Dentro del input usamos f-string para insertar la cantidad de entradas que vamos a comprar
            nombres_asistentes.append(nombre) # El metodo append.() esta agregando a la lista los nombres que el usuario ingresó. 

        total = precios[tipo_de_entrada] * cantidad # 
        print("\nMonto final a pagar:", total) # con el print ingresamos una cadena de texto y el resultado de la variable total.

        nombre_reserva = input("¿A nombre de quien se realiza la reserva?: ") # Este input esta ingresando un string que es el nombre de quien reserva
        nombre_mayuscula = nombre_reserva.upper()  # usamos el método .upper() para poner en mayusculas el nombre de quien reserva. 

        print(f"\nGracias por utilizar Cine Visión, {nombre_mayuscula}") # Usamos dentro del print f-string para insertar una variable dentro del texto, que es el nombre en mayuscula.
        print("Tu reserva fue realizada con éxito. Te esperamos!\n") # Imprime confirmacion de reserva.

        opcion_valida = True  # Finaliza el menú principal


    elif opcion == "2": # Si elije la opcion 2, la condicion es verdadera, entonces imprime lo del print y sale del bucle. 
        print("\nCartelera disponible hoy:\n- Matrix: 18:00 hs\n- Intensamente: 20:30 hs\n- Homo Argentum: 22:00 hs\n\nGracias por consultar la cartelera de Cine Vision.")
        opcion_valida = True



    elif opcion == "3": # Es cuando el usuario eligio la opcion
        pelicula_reseña_valida = False # Bucle interno para validar que la opcion sea correcta, si el if que esta mas abajo es falso sigue en el bucle.
        while not pelicula_reseña_valida:# Usamos el While not que repite el bucle hasta que se ingrese una opcion verdadera.
            print("\n¿Qué pelicula viste? \n\n1-The Matrix, 1999\n2-Intensamente\n3-Homo Argentum") # Imprime opciones de pelicula
            pelicula_reseña = input("Selecciona la película: ") # Ingreso del usuario de la pelicula vista.

            if pelicula_reseña == "1" or pelicula_reseña == "2" or pelicula_reseña == "3": # Si se cumple las condiciones de if se transforma en true y te deja escribir la reseña.
                pelicula_reseña_valida = True
            else:
                print("\nOpción incorrecta, por favor marca una opción valida.") # si la condicion es falsa, osea ingresa algo diferente de 1, 2 ó 3 imprime "opción incorrecta, por favor marca una opción valida."
        reseña = input("Escribi tu reseña: ") # Usuario ingresa una reseña mediante input. Se hace una pausa hasta que el usuario ingresa la reseña. 
        puntuacion = int(input("Del 1 al 5, ¿qué puntuación le das?: ")) # El input hace una pausa hasta que el usuario ingrese un numero entero del 1 al 5, usamos int para transformar en entero lo ingresado. 
        while puntuacion < 1 or puntuacion > 5: # Usamos el ciclo While para que se repita el bucle si el numero ingresado es un numero menor a 1 o mayor a 5
            print("La puntuación debe estar entre 1 y 5.") 
            puntuacion = int(input("Del 1 al 5, ¿qué puntuación le das?: ")) # Da la opcion de ingresar ingresa los datos y los transforma en enteros.
        if  puntuacion == 5: # Si es igual a 5 da una opinion positiva
            print("\n\nNos alegra que hayas disfrutado la película.\n¡Muchas gracias por dejarnos tu opinión!")
        elif puntuacion >= 3:# Si es igual a 3 dice que sigue mejorando.
            print("\n\nGracias por tu comentario. Seguiremos mejorando.\n¡Muchas gracias por dejarnos tu opinión!")
        else: # Si es igual a 1 ó 2 nos promete mejorar el servicio
            print("\n\nLamentamos que tu experiencia no haya sido la mejor.\n¡Muchas gracias por dejarnos tu opinión!")
        opcion_valida = True # Si se da esto se transforma en true osea verdadero y sale del bucle.
