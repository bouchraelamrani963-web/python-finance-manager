from decimal import Decimal


class Transactie:
    def __init__(self, id, soort, datum, categorie, omschrijving, bedrag):
        self.id = id
        self. soort = soort
        self. datum = datum
        self. categorie = categorie
        self. omschrijving = omschrijving
        self.bedrag = Decimal(str(bedrag))
        
    def naar_dict(self):
        return {
    
            "id": self.id,
            "soort": self.soort,
            "datum": self.datum,
            "categorie": self.categorie,
            "omschrijving": self.omschrijving,
            "bedrag": str(self.bedrag)
        }
    