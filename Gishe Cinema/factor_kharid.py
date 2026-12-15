


import data



def factor():

    data.mablaghe_kol_takjfif=sum(data.gheymate_kol)

    if data.tedad_bilite_adi + data.tedad_bilite_vip > 5:
        data.takhfif = data.mablagh_kol_takhfif * 0.15
        data.mablaghe_akhar = data.mablagh_kol_takhfif - data.takhfif
        print("shoma bishtar az 5 bilit kharidin!")
        print("mablaghe pardakhti ba takhfif:", data.mablaghe_akhar)
    
    else:
        data.takhfif = 0
        data.mablaghe_akhar = data.mablagh_kol_takhfif

    print("------FACTOR------")
    print("tedad bilite adi:",data.tedad_bilite_adi)
    print("tedad bilite vip:",data.tedad_bilite_vip)
    print("mablaghe kol:",data.mablaghe_kol_takhfif)
    print("mablaghe takhfif:",data.takhfif)
    print("mablaghe pardakhti:",data.mablaghe_akhar)
