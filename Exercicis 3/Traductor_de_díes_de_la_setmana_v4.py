def traductor_stringerian():
    dia = int(input("Dia de la setmana (1-7): "))
    match dia:
        case 1:
            print("Traducció: dilluns")
        case 2:
            print("Traducció: dimarts")
        case 3:
            print("Traducció: dimecres")
        case 4:
            print("Traducció: dijous")
        case 5:
            print("Traducció: divendres")
        case 6:
            print("Traducció: dissabte")
        case 7:
            print("Traducció: diumenge")
        case _:
            print("Has d'introduir un número de l'1 al 7.")

def traductor_interian():
    dia = input("Dia de la setmana: ").lower()
    match dia:
        case "dilluns":
            print("Traducció: 1")
        case "dimarts":
            print("Traducció: 2")
        case "dimecres":
            print("Traducció: 3")
        case "dijous":
            print("Traducció: 4")
        case "divendres":
            print("Traducció: 5")
        case "dissabte":
            print("Traducció: 6")
        case "diumenge":
            print("Traducció: 7")
        case _:
            print("Dia de la setmana no reconegut.")

pregunta = input("És vostè Interià (I) o Stringerià (S)?: ").upper()

if pregunta == "I":
    traductor_interian()
elif pregunta == "S":
    traductor_stringerian()
else:
    print("Escriu 'I' o 'S'")