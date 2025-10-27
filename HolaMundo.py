print("¡Hola Mundo!")

# Captura de datos del usuario para realizar una suma
print("\n--- Calculadora de Suma ---")
try:
    # Solicitar el primer número
    numero1 = float(input("Ingresa el primer número: "))
    
    # Solicitar el segundo número
    numero2 = float(input("Ingresa el segundo número: "))
    
    # Realizar la suma
    suma = numero1 + numero2
    
    # Mostrar el resultado
    print(f"\nEl resultado de {numero1} + {numero2} = {suma}")
    
except ValueError:
    print("Error: Por favor ingresa números válidos.")