

import data

def bilit_vip():
   
    
    
    tedad=int(input("chand ta bilite vip mikhay?"))

    data.tedad_bilite_vip+=tedad

    gheymate_vip=tedad*200

    data.gheymate_kol.append(gheymate_vip)
    print(data.tedad_bilite_vip,"bilit kharidari shod!",gheymate_vip)
        