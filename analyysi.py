while True:
    from collections import Counter

    avaa = input("anna tekstitiedoston nimi: ")

    tiedostonimi = avaa + ".txt"

    try:
        with open(tiedostonimi, "r", encoding='utf-8') as f:        
            teksti= f.read()
            print(teksti)
            print('tekstissä on ' + str(len(teksti)) + ' merkkiä')
            sanat = teksti.split()
            print('tekstissä on ' + str(len(sanat)) + ' sanaa')
            laskuri = Counter(sanat)
            yleisimmat = laskuri.most_common(5)
            print('yleisimmät sanat ovat')
            for sana, maara in yleisimmat:
                print(sana)

   

        merkit = teksti.replace(" ", "")

        merkkilaskuri = Counter(merkit)

        yleisimmat_merkit = merkkilaskuri.most_common(5)

        print("Yleisimmät merkit ovat")

        for merkki, maara in yleisimmat_merkit:
                print(merkki)


    except FileNotFoundError:
            print("tiedostoa ei ole")
