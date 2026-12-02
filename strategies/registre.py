

"""SINGLETON DESIGN PATTERN"""


class Registre:

     _instance = None



     def __new__(cls):     #cls = class
          if Registre._instance is None:
            Registre._instance = super().__new__(cls)

          return Registre._instance

     def __init__(self):
         if not hasattr(self,"reservations"):
             self.reservations = []


     def ajouter(self, nom_client, billet):
         self.reservations.append((nom_client,billet))


     def liste(self):
         return self.reservations



     def total(self):
        return len (self.reservations)
         
r1 = Registre()
r2 = Registre()   
     
r1.ajouter("Marie", "billet1")
print(r2.total())


print(r2.liste())






