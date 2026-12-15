


from entekhab_tabaqe import entekhab_tabaqe
from namayeshe_tabaqe import namayeshe_tabaqe
from bazgasht import bazgasht
from tedad_harekat import namayeshe_harekat


tabaqe_feli=0
tedad_harekat=0
tarikhe_harekat=[]


while True:
    print("wellcome!")

    while True:
        menu_asansor=input("1.entekhab tabaqe\n2.namayeshe tabaqe feli\n3.bazgasht be tabaqe 0\n4.tedad harakat ha\n5.exit")
        match menu_asansor:
            case"1":
                entekhab_tabaqe(tabaqe_feli,tedad_harekat,tarikhe_harekat)
            case"2":
              namayeshe_tabaqe(tabaqe_feli)

            case"3":
              bazgasht(tabaqe_feli,tedad_harekat,tarikhe_harekat)

            case"4":
              namayeshe_harekat(tedad_harekat,tarikhe_harekat)
              

            case"5":
              print("khodafezzzz!")