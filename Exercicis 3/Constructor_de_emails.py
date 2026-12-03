def constructor_email(nom,cognom,domini):
    correu = (nom) + (cognom) + "@" + (domini)
    return correu
nom = input("Nom: ")
cognom = input("Cognom: ")
domini = input("Domini: ")

correo_def = constructor_email(nom,cognom,domini).lower()
print ("Email: ",correo_def)