

from score import emtiyaz


def azmon3(q3:"1")->list:


   match q3:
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

