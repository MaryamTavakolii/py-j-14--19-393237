

from detail import mojodi

def bardashti()->None:

    mablagh=int(input("mablaghe bardashti ra vared konid:"))
    mojodi_nahaee=sum(mojodi)
    if 0<mablagh<=5000 and mablagh<=mojodi_nahaee:
         mojodi.append(-mablagh)
         mojodi_nahaee=sum(mojodi)
         print("bardasht anjam shod!")
         print("mojodi alan shoma:",mojodi_nahaee)
    elif mablagh>5000:
        if mojodi_nahaee>0:
             mojodi.append(-mojodi_nahaee)
             print("tamam mojodi shoma bardasht shod!")
             print("mablaghe bardashti:",mojodi_nahaee)
             print("mojidi baghi mande:",sum(mojodi))
             print("shoma",mablagh-mojodi_nahaee,"kasri baraye bardasht darin!")
    