"""
Trabajo integrador - Matemática + Programación (UTN)
Tema: Conversión de Números (Decimal ↔ Binario)
"""

# Controla el bucle principal del programa
seguir = True

while seguir:
    # Menú principal de opciones
    print("\n=== CONVERSOR DE NÚMEROS ===")
    print("1) Decimal → Binario")
    print("2) Binario → Decimal")
    print("3) Salir")

    # Leo la opción y elimino espacios extremos por seguridad
    opcion = input("Elegí opción: ").strip()

    # ---------------------------------------------------------
    # Opción 1: Decimal a Binario
    # ---------------------------------------------------------
    if opcion == "1":
        num_decimal = input("Ingresá un número decimal (entero >= 0): ").strip()

        # Validación: que no esté vacío y que todos los caracteres sean dígitos 0-9
        valido = len(num_decimal) > 0
        i = 0
        while i < len(num_decimal):
            # Si encuentra algo que no sea un dígito, invalida
            if num_decimal[i] < "0" or num_decimal[i] > "9":
                valido = False
            i += 1

        if valido:
            # Conversión manual de texto a entero (sin usar int())
            num = 0
            j = 0
            while j < len(num_decimal):
                dig = ord(num_decimal[j]) - 48   # '0' vale 48 en ASCII
                num = num * 10 + dig             # acumulo el valor numérico
                j += 1

            # Convertir el entero a binario por divisiones sucesivas entre 2 (guardando restos)
            restos = []  # guardará '0' o '1'
            if num == 0:
                # Caso especial: el binario de 0 es "0"
                restos.append("0")
            else:
                while num > 0:
                    resto = num % 2               # resto de dividir por 2 (bit menos significativo)
                    if resto == 0:
                        restos.append("0")
                    else:
                        restos.append("1")
                    num = num // 2                # división entera por 2 (desplaza a la derecha)

            # Invertir la lista de restos para formar el binario correcto (MSB → LSB)
            binario = ""
            k = len(restos) - 1
            while k >= 0:
                binario = binario + restos[k]
                k -= 1

            print(">>>>>> Resultado en binario:", binario)

        else:
            # Mensaje claro si la validación falla
            print("❌ Error: ingresaste algo que no es un número decimal válido (solo dígitos 0-9).")

    # ---------------------------------------------------------
    # Opción 2: Binario a Decimal
    # ---------------------------------------------------------
    elif opcion == "2":
        num_binario = input("Ingresá un número binario (solo 0 y 1): ").strip()

        # Validación: que no esté vacío y que contenga únicamente '0' o '1'
        valido = len(num_binario) > 0
        i = 0
        while i < len(num_binario):
            if num_binario[i] != "0" and num_binario[i] != "1":
                valido = False
            i += 1

        if valido:
            # Conversión de binario (string) a decimal por valor posicional
            decimal = 0
            potencia = 1               # representa 2^0 al inicio
            j = len(num_binario) - 1   # recorro de derecha a izquierda (LSB → MSB)
            while j >= 0:
                if num_binario[j] == "1":
                    decimal = decimal + potencia
                potencia = potencia * 2  # avanzo a la siguiente potencia de 2
                j -= 1

            print(">>>>>> Resultado en decimal: ", decimal)

        else:
            print("❌ Error: el número ingresado no es binario válido (solo 0 y 1).")

    # ---------------------------------------------------------
    # Opción 3: Salir del programa
    # ---------------------------------------------------------
    elif opcion == "3":
        print("¡Gracias! Fin del programa.")
        seguir = False

    # ---------------------------------------------------------
    # Opción inválida (cualquier otra cosa)
    # ---------------------------------------------------------
    else:
        print("Opción inválida. Probá de nuevo.")
