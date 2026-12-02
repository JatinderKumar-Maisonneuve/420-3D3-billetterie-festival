from .base import StrategieTri


class Par_categories(StrategieTri):

    def regroup(self, festival):



        programme = {}

        for journee in festival.journees:
            for spectacle in journee.spectacles:
               categorie = spectacle.categorie


               if categorie not in programme:
                   programme[categorie] = []

               programme[categorie].append(spectacle)

        return programme