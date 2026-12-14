


from score import emtiyaz

def porsesh6(q6:"2")->list:


    match q6:
        case "1":
             print("ghalat!")
             emtiyaz.append(-1)
             print(sum(emtiyaz))
        case"2":
             print("dorost!")
             emtiyaz.append(2)
             print(sum(emtiyaz))
        case _:
             print("namotabar")
