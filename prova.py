# Monthly income input and validation
sou = int(input("How much do you earn per month? "))

while sou < 0:
    print("This number is not valid")
    sou = int(input("How much do you earn per month? "))

# Water expense input and validation
aigua = int(input("How much do you pay for water per month? "))

while aigua < 0:
    print("This number is not valid")
    aigua = int(input("How much do you pay for water per month? "))

# Rent expense input and validation
lloguer = int(input("How much do you pay for rent per month? "))

while lloguer < 0:
    print("This number is not valid")
    lloguer = int(input("How much do you pay for rent per month? "))

# Electricity expense input and validation
llum = int(input("How much do you pay for electricity per month? "))

while llum < 0:
    print("This number is not valid")
    llum = int(input("How much do you pay for electricity per month? "))

# Gas expense input and validation
gas = int(input("How much do you pay for gas per month? "))

while gas < 0:
    print("This number is not valid")
    gas = int(input("How much do you pay for gas per month? "))

# Food expense input and validation
menjar = int(input("How much do you pay for food per month? "))

while menjar < 0:
    print("This number is not valid")
    menjar = int(input("How much do you pay for food per month? "))

# Calculations
despeses = aigua + lloguer + llum + gas + menjar
estalvis_mensuals = sou - despeses
no_estalvis = despeses >= sou

if no_estalvis == True:
    print("You haven't saved anything, you freaking 'mileurista'")

else:
    print("Your monthly savings are: ", estalvis_mensuals, "$")
    
    intencio_usuari = input("What else do you want to know? (Savings: trimestrals / semestrals / anuals) ")

    if intencio_usuari == "trimestrals":
        estalvis_trimestrals = estalvis_mensuals * 3
        print("Your quarterly savings are: ", estalvis_trimestrals, "$")
        intencio_usuari_2 = input("Do you want to know how much you would have earned if you invested this in the SP500? ")
        
        # Logic fix: comparing the variable against each option
        if intencio_usuari_2 == "yes" or intencio_usuari_2 == "Yes":
            print("You would have made: ", estalvis_trimestrals * 1.025)
        else: 
            print("That's it")

    elif intencio_usuari == "semestrals":
        estalvis_semestrals = estalvis_mensuals * 6
        print("Your semi-annual savings are: ", estalvis_semestrals, "$")
        intencio_usuari_2 = input("Do you want to know how much you would have earned if you invested this in the SP500? ")
        
        if intencio_usuari_2 == "yes" or intencio_usuari_2 == "Yes":
            print("You would have made: ", estalvis_semestrals * 1.05)
        else: 
            print("That's it")

    elif intencio_usuari == "anuals":
        estalvis_anuals = estalvis_mensuals * 12
        print("Your annual savings are: ", estalvis_anuals, "$")
        intencio_usuari_2 = input("Do you want to know how much you would have earned if you invested this in the SP500? ")
        
        if intencio_usuari_2 == "yes" or intencio_usuari_2 == "Yes":
            print("You would have made: ", estalvis_anuals * 1.1)
        else: 
            print("That's it")