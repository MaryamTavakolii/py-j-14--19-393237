



def bazgasht(tabaqe_feli, tedad_harekat, tarikhe_harekat):

    while tabaqe_feli > 0:

        tabaqe_feli -= 1
        tedad_harekat += 1

        tarikhe_harekat.append(tabaqe_feli)

        print("harekat be tabaqe:", tabaqe_feli)

    print("asansor be tabaqe 0 bargasht!")