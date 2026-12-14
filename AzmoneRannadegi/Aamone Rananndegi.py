







from azmone1 import azmon1
from azmone2 import azmon2
from azmone3 import azmon3
from azmone4 import azmon4
from azmone5 import azmon5
from score import emtiyaz as nomarat


while True:
    print("wellcome!")

    while True:
        menu_azmone_rananndegi=input("1.azmon\n2.natije\n3.exit\n")
        match menu_azmone_rananndegi:
            case "1":
                Q1=input("1.chand metr mande be pich sebghat mamnoe?:1.45 2.50")
                azmon1(q1=Q1)

                Q2=input("hadeaksare sorat dar jade asli boron shahri?1:95 2:100")
                azmon2(q2=Q2)

                Q3=input("hengame park haghe taghadom ba che mashini ast?:1.dar hale park 2.mashini ke sorate bishtari darad")
                azmon3(q3=Q3)

                Q4=input("kamarband ra baad az che kari bayad bast?: 1:harekat kardan 2:roshan kardabe motor")
                azmon4(q4=Q4)

                Q5=input("dar jade khis fasele zamani imen ba mashine jolo chand saniyas?:1.5sec 2.4sec")
                azmon5(q5=Q5)
            case"2":
                  print("emtiyaze shoma:",sum(nomarat))
                  
                


