
from score import emtiyaz

def porsesh1(q1:"2")->list:


    match q1:
        case "1":
             print("ghalat!")
             emtiyaz.append(-1)
             print(sum(emtiyaz))
        case"2":
             print("dorost!")
             emtiyaz.append(2)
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