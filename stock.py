from datetime import date


class Stock:
    def __init__(self, produit_id: int, quantite: int, date_entree: date):
        """Initialise un stock pour un produit.

        Args:
            produit_id: Identifiant du produit.
            quantite: Quantité initiale en stock.
            date_entree: Date d'entrée du produit en stock.

        Returns:
            None.

        Raises:
            None.
        """
        self.produit_id = produit_id
        self.quantite = quantite
        self.date_entree = date_entree

    def mettre_a_jour_quantite(self, nouvelle_quantite: int):
        """Met à jour la quantité en stock.

        Args:
            nouvelle_quantite: Nouvelle quantité, qui doit être positive ou nulle.

        Returns:
            None.

        Raises:
            ValueError: Si la nouvelle quantité est négative.
        """
        if nouvelle_quantite < 0:
            raise ValueError("La quantité ne peut pas être négative")
        self.quantite = nouvelle_quantite

    def alerter_stock_faible(self, seuil: int = 10) -> bool:
        """Indique si la quantité atteint le seuil de stock faible.

        Args:
            seuil: Quantité minimale déclenchant l'alerte (incluse).

        Returns:
            True si la quantité est inférieure ou égale au seuil, sinon False.

        Raises:
            ValueError: Si le seuil est négatif.
        """
        if seuil < 0:
            raise ValueError("Le seuil ne peut pas être négatif")
        return self.quantite <= seuil