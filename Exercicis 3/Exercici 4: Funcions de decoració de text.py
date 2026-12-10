#Codigo colores
VERMELL ="\033[91m"
VERD="\033[92m"
GROC="\033[93m"
BLAU="\033[94m"
MORAT="\033[95m"
CIAN="\033[96m"
BLANC="\033[97m"
NEGRE="\033[30m"

#Estilo de letra
NEGRETA="\033[1m"
CURSIVA="\033[3m"
SUBRATLLA="\033[4m"
#Texto normal
RESET="\033[0m"
def vermell(text):
    return f"{VERMELL}{text}{RESET}"

def verd(text):
    return f"{VERD}{text}{RESET}"

def groc(text):
    return f"{GROC}{text}{RESET}"

def blau(text):
    return f"{BLAU}{text}{RESET}"

def color(text, nom_color):
    colors = {
        "vermell": VERMELL,
        "verd": VERD,
        "groc": GROC,
        "blau": BLAU,
    }
    
    codi = colors.get(nom_color.lower())
    
    if codi:
        return f"{codi}{text}{RESET}"
    return text

def negreta(text):
    return f"{NEGRETA}{text}{RESET}"

def cursiva(text):
    return f"{CURSIVA}{text}{RESET}"

def subrralla(text):
    return f"{SUBRATLLA}{text}{RESET}"

def estil(text, nom_estil):
    estils = {
        "negreta": NEGRETA,
        "cursiva": CURSIVA,
        "subrralla": SUBRATLLA,
        "subratllat": SUBRATLLA
    }
    
    codi = estils.get(nom_estil.lower())
    
    if codi:
        return f"{codi}{text}{RESET}"
    return text

print(vermell("Hola en vermell"))
print(verd("Hola en verd"))
print(color("Hola en groc", "groc"))
print(color("Sense color", "taronja"))

print(negreta("Text en negreta"))
print(cursiva("Text en cursiva"))
print(subrralla("Text subratllat"))
print(estil("Text amb estil genèric", "cursiva"))

print(negreta(blau("Text blau i en negreta")))