from datetime import datetime
from itertools import count


class CompteBancaire:
    _compteur = count(1)

    def __init__(self, solde_initial=0.0):
        if solde_initial < 0:
            raise ValueError("Le solde initial ne peut pas être négatif.")
        self.__id = f"CB-{next(CompteBancaire._compteur):04d}"
        self.__solde = float(solde_initial)
        self.__operations = []
        self.__noter("ouverture", self.__solde)

    def __noter(self, type_operation, montant):
        self.__operations.append(
            (datetime.now(), type_operation, montant, self.__solde)
        )

    @property
    def identifiant(self):
        return self.__id

    def deposer(self, montant):
        if montant <= 0:
            return False
        self.__solde += montant
        self.__noter("dépôt", montant)
        return True

    def retirer(self, montant):
        if not 0 < montant <= self.__solde:
            return False
        self.__solde -= montant
        self.__noter("retrait", montant)
        return True

    def get_solde(self):
        return self.__solde

    def releve(self):
        lignes = [f"Relevé du compte {self.__id}"]
        for date, type_operation, montant, solde in self.__operations:
            lignes.append(
                f"{date:%d/%m/%Y %H:%M:%S} | {type_operation:<9} | "
                f"{montant:>8.2f}€ | solde : {solde:.2f}€"
            )
        return "\n".join(lignes)


class Client:
    def __init__(self, nom):
        self.nom = nom
        self._comptes = []
        self.ouvrir_compte()  # composition : le client crée son compte

    def ouvrir_compte(self, solde_initial=0.0):
        compte = CompteBancaire(solde_initial)
        self._comptes.append(compte)
        return compte

    @property
    def compte(self):
        """Compte principal (compatible avec l'énoncé)."""
        return self._comptes[0]

    @property
    def comptes(self):
        return tuple(self._comptes)

    def afficher(self):
        print(f"Client : {self.nom}, Solde : {self.compte.get_solde()}€")

    def afficher_tous(self):
        print(f"Comptes de {self.nom} :")
        for compte in self._comptes:
            print(f"  {compte.identifiant} : {compte.get_solde():.2f}€")


if __name__ == "__main__":
    cli = Client("Yassir")
    cli.compte.deposer(300)
    cli.compte.retirer(50)
    cli.afficher()

    cli.ouvrir_compte(1000)
    cli.afficher_tous()
    print(cli.compte.releve())
