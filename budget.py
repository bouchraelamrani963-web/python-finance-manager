budgetten = []

def voeg_budget_toe(budgetten, categorie, maand, bedrag):
    nieuw_budget = {
        "categorie": categorie,
        "maand": maand,
        "bedrag": bedrag}
    budgetten.append(nieuw_budget)
    return budgetten

    
        


