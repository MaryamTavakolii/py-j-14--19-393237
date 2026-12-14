


from sabte_masrafebargh import masrafe_mahane

def hazine(cost1=500,cost2=1000,cost3=1500)->None:


    total_masraf=sum(masrafe_mahane)

    if total_masraf<100:
        hazine=total_masraf*cost1 

    elif 100<=total_masraf<=300:
        hazine=total_masraf*cost2
    else:
        hazine=total_masraf*cost3
    
    print("majmoe masrafe shoma:",total_masraf)
    print("hazin pardakhti:",hazine,"toman")