

from detail import mojodi

def enteghal()->None:

    mablagh=int(input("mablagh entegha ra vared konid:"))
    shomre_kart=input("shomare kart maghsad ra vared konid:")
    if len(shomre_kart)!=16 and shomre_kart.isdecimal()!=True:            
         print("shomare kart namotabar!")
    else:
         print("enteghal vajh anjam shod!")