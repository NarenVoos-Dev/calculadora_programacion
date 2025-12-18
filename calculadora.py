def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: ¡División por cero no permitida!"
    return a / b

def calculadora():
    print("🚀 Selecciona una operación:")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")

    while True:
        eleccion = input("Ingresa la opción (1/2/3/4): ")

        # Verifica si la elección es válida
        if eleccion in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Ingresa el primer número: "))
                num2 = float(input("Ingresa el segundo número: "))
            except ValueError:
                print("Entrada no válida. Por favor, ingresa un número.")
                continue

            if eleccion == '1':
                print(f"Resultado de {num1} + {num2} = {sumar(num1, num2)}")

            elif eleccion == '2':
                print(f"Resultado de {num1} - {num2} = {restar(num1, num2)}")

            elif eleccion == '3':
                print(f"Resultado de {num1} * {num2} = {multiplicar(num1, num2)}")

            elif eleccion == '4':
                resultado = dividir(num1, num2)
                print(f"Resultado de {num1} / {num2} = {resultado}")
            
            otra_vez = input("¿Quieres hacer otro cálculo? (sí/no): ")
            if otra_vez.lower() != 'sí' and otra_vez.lower() != 'si':
                print("¡Adiós! 👋")
                break
        else:
            print("Opción no válida. Por favor, intenta de nuevo.")

if __name__ == "__main__":
    calculadora()