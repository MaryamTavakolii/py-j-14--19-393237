


from score import emtiyaz

def porsesh9(q9:"2")->list:

     match q9:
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
