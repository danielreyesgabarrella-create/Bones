sou = int(input("Quants diners guanyes al mes? "))

while sou < 0:
    print ("Aquest numero no és vàlid")
    sou = int(input("Quants diners guanyes al mes? "))

aigua = int(input("Quant pagues d'aigua al mes? "))

while aigua < 0:
    print ("Aquest numero no és vàlid")
    aigua = int(input("Quant pagues d'aigua al mes? "))


lloguer = int(input("Quant pagues de lloguer al mes? "))

while lloguer < 0:
    print ("Aquest numero no és vàlid")
    lloguer = int(input("Quant pagues de lloguer al mes? "))


llum = int(input("Quant pagues de llum al mes? "))

while llum < 0:
    print ("Aquest numero no és vàlid")
    llum = int(input("Quant pagues de llum al mes? "))


gas = int(input("Quant pagues de gas al mes? "))

while gas < 0:
    print ("Aquest numero no és vàlid")
    gas = int(input("Quant pagues de gas al mes? "))


menjar = int(input("Quant pagues de menjar al mes? "))

while menjar < 0:
    print ("Aquest numero no és vàlid")
    menjar = int(input("Quant pagues de menjar al mes? "))



despeses = aigua + lloguer + llum + gas + menjar
estalvis_mensuals = sou - despeses
no_estalvis = despeses >= sou

if no_estalvis == True:
    print("No has estalviat res fucking mileurista")


else:
    print ("Els teus estalvis mensuals són: ", estalvis_mensuals, "$")
    
    intencio_usuari = input("Què vols saber més? (Estalvis: trimestrals / semestrals / anuals) ")

    if intencio_usuari == "trimestrals":
        estalvis_trimestrals = estalvis_mensuals * 3
        print ("Els teus estalvis trimestrals són: ", estalvis_trimestrals, "$")
        intencio_usuari_2 = input ("Vols saber quant hauries guanyat si haguessis invertit aquests diners al SP500? ")
        
        # Corregit: comparem la variable contra cada opció. 
        # Si només poses 'or "Si"', Python llegeix el text "Si" com a un valor que sempre és veritat (True).
        if intencio_usuari_2 == "si" or intencio_usuari_2 == "Si":
            print ("Haguessis fet: ", estalvis_trimestrals * 1.025)
        else: print ("Ja esta")


    elif intencio_usuari == "semestrals":
        estalvis_semestrals = estalvis_mensuals * 6
        print ("Els teus estalvis semestrals són: ", estalvis_semestrals, "$")
        intencio_usuari_2 = input ("Vols saber quant hauries guanyat si haguessis invertit aquests diners al SP500? ")
        
        # Corregit: ara el 'or' comprova les dues condicions correctament
        if intencio_usuari_2 == "si" or intencio_usuari_2 == "Si":
            print ("Haguessis fet: ", estalvis_semestrals * 1.05)
        else: print ("Ja esta")


    elif intencio_usuari == "anuals":
        estalvis_anuals = estalvis_mensuals * 12
        print ("Els teus estalvis anuals són: ", estalvis_anuals, "$")
        intencio_usuari_2 = input ("Vols saber quant hauries guanyat si haguessis invertit aquests diners al SP500? ")
        
        # Corregit: evitem que el 'if' sigui sempre cert per culpa del text sol
        if intencio_usuari_2 == "si" or intencio_usuari_2 == "Si":
            print ("Haguessis fet: ", estalvis_anuals * 1.1)
        else: print ("Ja esta")