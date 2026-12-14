


from score import emtiyaz

def soal1(q1:"3")->list:

    match q1:
        case"1":
            print("ghalat!")
            emtiyaz.append(-10)
            print(sum(emtiyaz))
    
        case"2":
            print("ghalat!")
            emtiyaz.append(-10)
            print(sum(emtiyaz))
                        
    
        case"3":
            print("dorost!")
            emtiyaz.append(10)
            print(sum(emtiyaz))
            
    
        case"4":
            print("ghalat!")
            emtiyaz.append(-10)
            print(sum(emtiyaz))
    
        case _:
            print("entekhabe namotabar")