


masrafe_mahane=[]


def sabt(months:int)->list:

    masrafe_mahane.clear()

    for i in range (months):
        masrafe=int(input("masrafe mah ra vared konid:"))
        masrafe_mahane.append(masrafe)
    total_masraf=sum(masrafe_mahane)
    print("sabt shod!",total_masraf)
        