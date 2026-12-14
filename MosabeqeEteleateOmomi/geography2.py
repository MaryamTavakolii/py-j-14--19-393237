

from score import emtiyaz

def soal2(q2:"4")->list:

    match q2:
        case"1":
            print("ghalat!")
            emtiyaz.append(-10)
            print(sum(emtiyaz))
                       
        case"2":
            print("ghalat!")
            emtiyaz.append(-10)
            print(sum(emtiyaz))
                         
        case"3":
            print("ghalat!")
            emtiyaz.append(-10)
            print(sum(emtiyaz))
                        
        case"4":
            print("dorost!")
            emtiyaz.append(10)
            print(sum(emtiyaz))
    
        case _:
            print("entekhabe namotabar")