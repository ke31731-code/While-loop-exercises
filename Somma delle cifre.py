#Calcola la somma delle cifre di un numero

numero = int(input("Inserisci un numero  "))
somma = 0
i = numero

while i > 0:
    cifra = i%10
    somma += cifra    
    i //= 10 
print("La somma delle cifre del numero è: ", somma)