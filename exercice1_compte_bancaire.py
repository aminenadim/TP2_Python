class CompteBancaire:
    # Seuls attributs que __setattr__ accepte
    _ATTRIBUTS = {"_titulaire", "_CompteBancaire__solde", "_operations"}

    def __init__(self, titulaire, solde_initial=0):
        if solde_initial < 0:
            raise ValueError("Le solde initial ne peut pas être négatif.")
        self._titulaire = titulaire
        self.__solde = solde_initial
        self._operations = [("ouverture", solde_initial)]

    def __setattr__(self, nom, valeur):
        if nom not in self._ATTRIBUTS:
            raise AttributeError(f"Modification interdite : {nom}")
        super().__setattr__(nom, valeur)

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self._operations.append(("dépôt", montant))
        else:
            print("Montant invalide.")

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._operations.append(("retrait", montant))
        else:
            print("Fonds insuffisants ou montant invalide.")

    @property
    def solde(self):
        return self.__solde

    @property
    def operations(self):
        return tuple(self._operations)  # copie non modifiable

    def __str__(self):
        return f"Titulaire : {self._titulaire}, Solde : {self.solde} €"


class CompteEpargne(CompteBancaire):
    _ATTRIBUTS = CompteBancaire._ATTRIBUTS | {"_taux"}

    def __init__(self, titulaire, solde_initial=0, taux=0.03):
        if taux < 0:
            raise ValueError("Le taux ne peut pas être négatif.")
        super().__init__(titulaire, solde_initial)
        self._taux = taux

    def calculer_interet(self):
        """Intérêt sur un an, sans modifier le solde."""
        return self.solde * self._taux


if __name__ == "__main__":
    compte = CompteBancaire("Ali", 1000)
    compte.deposer(200)
    compte.retirer(150)
    print(compte)
    print("Solde accessible (lecture) :", compte.solde)
    print("Historique :", compte.operations)

    epargne = CompteEpargne("Sara", 2000, 0.025)
    print(f"Intérêt annuel : {epargne.calculer_interet():.2f} €")

    # Tentatives de modification directe
    for nom in ("solde", "__solde"):
        try:
            setattr(compte, nom, 500)
        except AttributeError as erreur:
            print("Refusé :", erreur)