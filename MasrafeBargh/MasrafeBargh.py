

from sabte_masrafebargh import sabt
from mohasebe_hazine import hazine
from namayesh_masraf import vaziyate_masraf


while True:
    print("wellcome!")

    while True:
        menu_masrafe_bargh=input("1.sabte masrafe bargh\n2.mohasebe hazine\n3.namayeshe vaziyate masraf\n4.exit\n")
        match menu_masrafe_bargh:
            case"1":
                 tedad_mah=int(input("masrafe chand mah ra sabt mikonid?:"))
                 sabt(months=tedad_mah)

            case"2":
                hazine()
               
            case"3":
                vaziyate_masraf()
                

            case"4":
                break
    