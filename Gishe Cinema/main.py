


from bilite_adi import bilit_adi
from bilite_vip import bilit_vip
from mohasebe_takhfif import takhfif
from factor_kharid import factor




while True:
    print("wellcome to cinema!")

    while True:
        menu_gishe_cinema=input("1.kharide bilite adi 100\n2.kharid bilite vip200\n3.mohasebe takhfif\n4.factor\n5.exit\n")
        match menu_gishe_cinema:
            case"1":
                bilit_adi()
                
            case"2":
                bilit_vip()
               
            case"3":
                 takhfif()

            case"4":
                 factor()

            case"5":
             print("khodafezzzzzz!")
             break

            case _:
                print("gozine eshtebah ast!")

