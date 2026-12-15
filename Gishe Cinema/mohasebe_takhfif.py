

import data

def takhfif():

    data.mablaghe_kol_takhfif=sum(data.gheymate_kol)

    if data.tedad_bilite_adi + data.tedad_bilite_vip >5:
        data.takhfif=data.mablaghe_kol_takhfif*0.15
        data.mablaghe_akhar=data.mablaghe_kol_takhfif-data.takhfif
        print("mablaghe pardakhti ba takhfif:",data.mablaghe_akhar)
   
    else:
        data.takhfif=0
        print("takhfif nadari!")


           