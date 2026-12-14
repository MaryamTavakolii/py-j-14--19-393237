


from score import emtiyaz

def porsesh2(q2:"1")->list:

    match q2:
        case"1":
             print("dorost!")
             emtiyaz.append(2)
             print(sum(emtiyaz))
        case"2":
             print("ghalat!")
             emtiyaz.append(-1)
             print(sum(emtiyaz))
        case"3":
             print("ghalat!")
             emtiyaz.append(-1)
             print(sum(emtiyaz))
        case"4":
             print("ghalat!")
             emtiyaz.append(-1)
             print(sum(emtiyaz))                                           
        case _:
             print("namotabar!")