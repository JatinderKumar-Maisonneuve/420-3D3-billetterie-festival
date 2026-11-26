class Spectacle:


    def __init__(self,nom,scene,heure,catagorie,places,prix_base,statut="disponible"):
 
        self.nom = nom
        self.scene = scene 
        self.heure = heure
        self.catagorie = catagorie
        self.places = places
        self.prix_base = prix_base
        self.statut = statut   # default "disponible"

    def __repr__(self):
        return f"Spectacle('{self.nom}', {self.heure})"

    
    def __eq__(self, autre):
        if not isinstance(autre, Spectacle):
            return NotImplemented
        return self.nom == autre.nom and self.heure == autre.heure
        
        
class Journee:


    def __init__(self,nom):    # journee =  "vendredi"
 
        self.nom = nom
        self.spectacles = []            # list of spectacles.



class Festival:
    def __init__(self,nom):

       self.nom = nom         # festival name 

       self.journees = []       # number of days.         



