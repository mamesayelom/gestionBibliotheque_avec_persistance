import bcrypt
class Utilisateur:

    def __init__(self, nom, prenom, email, mdp):
        self.nom = nom
        self.prenom = prenom
        self.email = email
        self.mdp = self._hash_password(mdp)

    def _hash_password(self, mdp):
        return bcrypt.hashpw(mdp.encode('utf-8'), bcrypt.gensalt())