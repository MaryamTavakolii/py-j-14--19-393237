



from os import system

from enteghal_vajh import enteghal
from moshahede_mojodi import moshahede
from variz import varizi
from bardasht import bardashti


while True:
    print("wellcome!")

    while True:
        menu_ATM=input("1.moshahede mojodi\n2.variz\n3.bardasht\n4enteghal vajh\n5.exit")
        match menu_ATM:
            case"1":
                system("cls")
                moshahede()
                
            case"2":
                 system("cls")
                 varizi()

            case"3":
                system("cls")
                bardashti()

            case"4":
                system("cls")
                enteghal()

            case"5":
                system("cls")
                print("khdafezzzzz!")
                break

            case _:
                system("cls")
                print("gozine namotabar")
               
                
                

                

              
    
        




                

            

        

            