


def entekhab_tabaqe(tabaqe_feli, tedad_harekat, tarikhe_harekat):

    tabaqe_entekhabi = int(input("kodom tabaqe mirid?: "))

    if tabaqe_entekhabi < 0 or tabaqe_entekhabi > 10:

        print("error! tabaqe ra dorost vared konid!")
    elif tabaqe_entekhabi > tabaqe_feli:

        while tabaqe_feli < tabaqe_entekhabi:

            tabaqe_feli += 1
            tedad_harekat += 1

            tarikhe_harekat.append(tabaqe_feli)

            print("harekat be tabaqe:", tabaqe_feli)

    elif tabaqe_entekhabi < tabaqe_feli:

        while tabaqe_feli > tabaqe_entekhabi:

            tabaqe_feli -= 1
            tedad_harekat += 1
            tarikhe_harekat.append(tabaqe_feli)
            print("harekat be tabaqe:", tabaqe_feli)

    else:

        print("shoma dar hamin tabaqe hastid!")