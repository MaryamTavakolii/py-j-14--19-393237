

import data


def bilit_adi():
    
    tedad=int(input("chand ta bilite adi mikhay?"))

    data.tedad_bilite_adi+=tedad

    gheymate_adi=tedad*100
    data.gheymate_kol.append(gheymate_adi)
    print(tedad,"bilit kharidari shod!",gheymate_adi)

