



def kharid_kif(mojodi_feli, sabade_kharid, mojodi_kife_pol):
    tedad = int(input("chand ta kif mikhay?: "))
    gheymat = tedad * 150

    if gheymat <= mojodi_feli:
        mojodi_feli -= gheymat
        mojodi_kife_pol.append(mojodi_feli)
        sabade_kharid.append(("kif", tedad))

        print("kharide shoma anjam shod!")
        print(gheymat, "toman az kife pol kam shod!")
        print("mojodi:", mojodi_feli)

    else:
        print("mojodie kife pol shoma kafi nist!")

    return mojodi_feli


def kharid_kafsh(mojodi_feli, sabade_kharid, mojodi_kife_pol):
    tedad = int(input("chand joft kafsh mikhay?: "))
    gheymat = tedad * 150

    if gheymat <= mojodi_feli:
        mojodi_feli -= gheymat
        mojodi_kife_pol.append(mojodi_feli)
        sabade_kharid.append(("kafsh", tedad))

        print("kharid shoma anjam shod!")
        print(gheymat, "toman az kife pol kam shod!")
        print("mojodi:", mojodi_feli)

    else:
        print("mojodie kife pol shoma kafi nist!")

    return mojodi_feli


def kharid_kolah(mojodi_feli, sabade_kharid, mojodi_kife_pol):
    tedad = int(input("chand ta kolah mikhay?: "))
    gheymat = tedad * 50

    if gheymat <= mojodi_feli:
        mojodi_feli -= gheymat
        mojodi_kife_pol.append(mojodi_feli)
        sabade_kharid.append(("kolah", tedad))

        print("kharid shoma anjam shod!")
        print(gheymat, "toman az kife pol kam shod!")
        print("mojodi:", mojodi_feli)

    else:
        print("mojodie kife pol shoma kafi nist!")

    return mojodi_feli


def menu_mahsolat(mojodi_feli, sabade_kharid, mojodi_kife_pol):
    entekhab = input("1.kif 150 2.kafsh 150 3.kolah 50\n")

    match entekhab:
        case "1":
            mojodi_feli = kharid_kif(mojodi_feli, sabade_kharid, mojodi_kife_pol)

        case "2":
            mojodi_feli = kharid_kafsh(mojodi_feli, sabade_kharid, mojodi_kife_pol)

        case "3":
            mojodi_feli = kharid_kolah(mojodi_feli, sabade_kharid, mojodi_kife_pol)

        case _:
            print("entekhab namotabar ast!")

    return mojodi_feli