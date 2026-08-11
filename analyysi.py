while True:
    avaa = input("anna tekstitiedoston nimi: ")

    tiedostonimi = avaa + ".txt"

    try:
        with open(tiedostonimi, "r", encoding='utf-8') as f:        
            teksti= f.read()
            print(teksti)
            print('tekstissä on ' + str(len(teksti)) + ' merkkiä')
            sanat = teksti.split()
            print('tekstissä on ' + str(len(sanat)) + ' sanaa')
    except FileNotFoundError:
        print("tiedostoa ei ole")

    


