from flask import Flask, render_template, request
from models import Festival, Journee, Spectacle

app = Flask(__name__)

# --- Données de départ ---
# Vous remplacerez ces structures par vos propres classes au fil des stories.

# --- Données de départ ---
# Story 1 : les données sont maintenant des objets (Composite).

FESTIVAL = Festival("Festival Montréal en Fête")

vendredi = Journee("Vendredi")
vendredi.spectacles.append(Spectacle("Les Étoiles du Nord", "Grande Scène", "19h00", "pop", 5, 45.0))
vendredi.spectacles.append(Spectacle("DJ Soleil", "Grande Scène", "22h00", "électro", 5, 40.0))
vendredi.spectacles.append(Spectacle("Trio Harmonie", "Scène Jazz", "18h00", "jazz", 3, 35.0))

samedi = Journee("Samedi")
samedi.spectacles.append(Spectacle("Voix du Fleuve", "Grande Scène", "20h00", "folk", 5, 50.0))
samedi.spectacles.append(Spectacle("Quatuor Montréal", "Scène Classique", "17h00", "classique", 4, 55.0))
samedi.spectacles.append(Spectacle("Rythmes du Monde", "Scène Jazz", "21h00", "world", 3, 38.0))

dimanche = Journee("Dimanche")
dimanche.spectacles.append(Spectacle("Grand Finale", "Grande Scène", "21h00", "pop", 5, 60.0))
dimanche.spectacles.append(Spectacle("Jazz Fusion Session", "Scène Jazz", "16h00", "jazz", 3, 35.0))
dimanche.spectacles.append(Spectacle("Acoustic Corner", "Scène Émergence", "14h00", "folk", 2, 25.0))

FESTIVAL.journees.append(vendredi)
FESTIVAL.journees.append(samedi)
FESTIVAL.journees.append(dimanche)

@app.route("/")
def accueil():
    tri = request.args.get("tri", "jour")
    # Construction du programme par jour (par défaut, avant la story 2)
    programme = {j.nom: j.spectacles for j in FESTIVAL.journees}
    return render_template("accueil.html", festival=FESTIVAL, programme=programme, tri=tri)


if __name__ == "__main__":
    app.run(debug=True)


    