


from mahsolat import menu_mahsolat
from sabade_kharid import namayesh_sabade_kharid
from mojodi_kife_pol import namayesh_mojodi




mojodi_kife_pol=[500]
mojodi_feli=500
sabade_kharid=[]


while True:
    print("wellcome!")

    while True:
        menu_foroshgah_maryam=input("1.mahsolat:\n2.sabade kharid:\n3.mojodi kife pol:\n4.exit\n")
        match menu_foroshgah_maryam:
            case"1":
                mojodi_feli=menu_mahsolat(mojodi_feli,sabade_kharid,mojodi_kife_pol)
           
            case"2":
                namayesh_sabade_kharid(sabade_kharid)
            
            case"3":
                namayesh_mojodi(mojodi_feli)                                           
                                            
            
            case"4":
                print("exit,hichi nemikhariiiii?")

            case _:
                print("entekhab namotabar ast!")
    
                            
                            
                    