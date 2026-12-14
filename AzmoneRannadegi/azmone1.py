


from score import emtiyaz

def azmon1(q1:"2")->list:

    match q1:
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


def azmon2(q2:"1")->list:

    match q2:
            case"1":
                print("dorost!")
                emtiyaz.append(10)
                print(sum(emtiyaz))
            case "2":
                print("ghalat!")
                emtiyaz.append(-10)
                print(sum(emtiyaz))
            case _:
                 print("entekhabe namotabar")