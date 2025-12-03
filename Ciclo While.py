#Utente inserisce numero positivo 

#Numero positivo inserito(termina programma)
while True:
    numero = int(input("Inserisci un numero  "))
    if numero > 0:
        print(f"Hai inserito il seguente numero:", numero)
        print("FINE PROGRAMMA")
        break
#Continua a chiedere di inserire un numero positivo
    else:
        print("Per favore inserisci un numero positivo")