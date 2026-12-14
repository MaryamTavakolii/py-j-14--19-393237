


from score import emtiyaz

def porsesh8(q8:"1")->list:


    match q8:
        case"1":
             print("dorost!")
             emtiyaz.append(2)
             print(sum(emtiyaz))
        case"2":
             print("ghalat!")
             emtiyaz.append(-1)
             print(sum(emtiyaz)) 
        case _:
             print("namotabar")