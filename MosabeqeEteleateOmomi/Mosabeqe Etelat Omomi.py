
from sport1 import porsesh1
from sport2 import porsesh2
from sport3 import porsesh3
from geography1  import soal1
from geography2 import soal2
from score import emtiyaz as nomarat

while True:
    print("wellcome")


    while True:
     menu_mosabeghe=input("1.varzehi\n2.joghrafia\n3.namayeshe emtiyaz\n")
     match menu_mosabeghe:
        case"1":
            Q1_varzeshi=input("tedade gole meli Ali Dae?1.110 2.109")
            porsesh1(q1=Q1_varzeshi)
        
            Q2_varzeshi=input("tedad grand slams Serena Williams?1.23 2.15")
            porsesh2(q2=Q2_varzeshi)
       
            Q3_varzeshi=input("tedad bazikon haye yek tim basketball?1.5 2.4")
            porsesh3(q3=Q3_varzeshi)
  
        case"2":
            Q1_joghrafia=input("paytakhte holand?1.Lahe 2.Paris 3.Amsterdam 4.Copenhagen")
            soal1(q1=Q1_joghrafia)                 
            Q2_joghrafia=input("bozorg tarin bandare jahan?1.Busan 2.Rotterdam 3.Houston 4.shanghai")
            soal2(q2=Q2_joghrafia)
            
        case "3":   
            print("emtiyaze shoma:",(sum(nomarat)))            
        

                
                                             

                
    