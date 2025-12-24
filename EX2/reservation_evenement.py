import logging

# =========================
# Configuration du logger
# =========================
logging.basicConfig(
    filename='reservations.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# =========================
# Exceptions personnalisées
# =========================
class ReservationException(Exception):
    """Classe de base pour les exceptions de réservation."""
    def __init__(self, message):
        super().__init__(message)


class CapaciteDepasseeException(ReservationException): pass
class NombreInvalideException(ReservationException): pass
class NomClientInvalideException(ReservationException): pass


# =========================
# Classe métier
# =========================
class Evenement:
    def __init__(self, nom: str, capacite: int):
        if not nom.strip():
            raise ValueError("Le nom de l'événement ne peut pas être vide.")
        if capacite <= 0:
            raise ValueError("La capacité doit être positive.")

        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0

    def reserver(self, nom_client: str, nb_places: int):
        try:
            if not nom_client.strip():
                raise NomClientInvalideException("Nom du client requis.")
            if nb_places <= 0:
                raise NombreInvalideException("Nombre de places invalide.")
            if self.places_reservees + nb_places > self.capacite:
                raise CapaciteDepasseeException("Capacité dépassée.")

            self.places_reservees += nb_places
            msg = f"Réservation confirmée pour {nom_client} ({nb_places} places)."
            print(msg)
            logging.info(msg)

        except ReservationException as e:
            logging.error(f"Échec réservation {nom_client}: {e}")
            raise

    def afficher(self):
        print(f"Événement: {self.nom} — {self.places_reservees}/{self.capacite} places réservées")


# =========================
# Programme principal
# =========================
if __name__ == "__main__":
    event = Evenement("Concert", 5)

    essais = [
        ("Alice", 2),
        ("", 1),           # nom invalide
        ("Bob", -1),       # nombre invalide
        ("Charlie", 4),    # capacité dépassée
        ("David", 3)       # réservation valide
    ]

    for nom, nb in essais:
        try:
            event.reserver(nom, nb)
        except ReservationException as e:
            print("Erreur:", e)

    event.afficher()
