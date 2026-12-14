


from score import emtiyaz


def azmon4(q4:"2")->list:


    match q4:
           case"1":
                print("ghalat!")
                emtiyaz.append(-10)
                print(sum(emtiyaz))
           case "2":
                print("dorost!")
                emtiyaz.append(10)
                print(sum(emtiyaz))
           case _:
                print("entekhabe namotabar") 