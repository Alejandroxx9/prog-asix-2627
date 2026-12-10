print ("Calculadora Bàsica")
print (42*"=")

def comprobar_calculadora(operacio):
    if operacio not in ["+", "-", "*", "/"]:
        print("Operació no vàlida. Si us plau, introdueix una operació vàlida.")

operacio=input("Introdueix l'operació que vols realitzar (+, -, *, /): ")
operacio = comprobar_calculadora(operacio)