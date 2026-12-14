

from score import emtiyaz

def porsesh5(q5:"3")->list:

     match q5:
        case"1":
             print("ghalat!")
             emtiyaz.append(-1)
             print(sum(emtiyaz))
        case"2":
             print("ghalat!")
             emtiyaz.append(-1)
             print(sum(emtiyaz))
        case"3":
             print("dorost!")
             emtiyaz.append(2)
             print(sum(emtiyaz))
        case"4":
             print("ghalat!")
             emtiyaz.append(-1)
             print(sum(emtiyaz))                                           
        case _:
             print("namotabar!")

