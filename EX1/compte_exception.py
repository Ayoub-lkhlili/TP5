# =========================
# Exceptions personnalisées
# =========================
class TransactionException(Exception):
    """Classe de base pour toutes les exceptions liées aux transactions."""
    pass


class SoldeInsuffisantException(TransactionException):
    def __init__(self, message="Solde insuffisant pour cette opération."):
        super().__init__(message)


class MontantNegatifException(TransactionException):
    def __init__(self, message="Le montant doit être positif."):
        super().__init__(message)


# =========================
# Classe CompteBancaire
# =========================
class CompteBancaire:
    def __init__(self, nom, solde=0.0):
        self.nom = nom
        if solde < 0:
            raise MontantNegatifException("Le solde initial ne peut pas être négatif.")
        self.solde = solde

    def deposer(self, montant):
        if montant <= 0:
            raise MontantNegatifException()
        self.solde += montant

    def retirer(self, montant):
        if montant <= 0:
            raise MontantNegatifException()
        if montant > self.solde:
            raise SoldeInsuffisantException()
        self.solde -= montant

    def afficher(self):
        print(f"Compte: {self.nom}, Solde: {self.solde:.2f} €")


# =========================
# Programme principal
# =========================
if __name__ == "__main__":
    try:
        compte = CompteBancaire("Alice", 100)
        compte.afficher()

        print("\nTentative de retrait de 150 € :")
        compte.retirer(150)

    except TransactionException as e:
        print("Erreur:", e)

    print("\nTentative de dépôt de -50 € :")
    try:
        compte.deposer(-50)
    except TransactionException as e:
        print("Erreur:", e)

    print("\nDépôt valide de 200 € :")
    compte.deposer(200)
    compte.afficher()

    print("\nRetrait valide de 50 € :")
    compte.retirer(50)
    compte.afficher()
