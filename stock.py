from datetime import date
class Stock:
 def __init__(self, produit_id: int, quantite: int, date_entree: date):
 self.produit_id = produit_id
 self.quantite = quantite
 self.date_entree = date_entree
 def mettre_a_jour_quantite(self, nouvelle_quantite: int):
 # TODO: Demandez à l'IA d'implémenter cette méthode
 pass
 def alerter_stock_faible(self, seuil: int = 10) -> bool:
 # TODO: Demandez à l'IA d'implémenter cette méthode
 pass