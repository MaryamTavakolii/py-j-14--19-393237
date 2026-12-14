


from sabte_masrafebargh import masrafe_mahane

def vaziyate_masraf()->None:

    total_masraf=sum(masrafe_mahane)
    
    if total_masraf<200:
         print("kam masraf!")

    elif total_masraf<=400:
         print("motevaset!")

    else:
         print("por masraf!")