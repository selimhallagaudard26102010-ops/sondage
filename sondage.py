import json, os, urllib.request

# Question, puis les réponses
SONDAGES = [
    ["Tu préfères ?", "Été", "Hiver"],
    ["Ta console préférée ?", "PC", "PlayStation", "Xbox", "Switch"],
    ["Tu es plutôt ?", "Du matin", "Du soir"],
    ["Meilleur repas ?", "Pizza", "Burger", "Tacos", "Sushi"],
    ["Ton animal préféré ?", "Chien", "Chat", "Autre"],
    ["Le soir tu fais quoi ?", "Jouer", "Série", "Vocal", "Dormir"],
    ["Tu préfères ?", "Film", "Série"],
    ["Ton style de jeu ?", "Tir", "Sport", "Aventure", "Construction"],
    ["Sucré ou salé ?", "Sucré", "Salé"],
    ["Ton super pouvoir ?", "Voler", "Invisibilité", "Téléportation"],
    ["Ta saison préférée ?", "Printemps", "Été", "Automne", "Hiver"],
    ["Tu préfères ?", "Mer", "Montagne"],
    ["Ta boisson ?", "Coca", "Jus", "Eau", "Sirop"],
    ["Ta musique ?", "Rap", "Pop", "Rock", "Électro"],
    ["Tu joues surtout ?", "Seul", "Avec des amis"],
]

numero = int(os.environ["GITHUB_RUN_NUMBER"]) - 1
question, *reponses = SONDAGES[numero % len(SONDAGES)]

data = {"poll": {
    "question": {"text": question},
    "answers": [{"poll_media": {"text": r}} for r in reponses],
    "duration": 24,
}}
requete = urllib.request.Request(
    os.environ["WEBHOOK"],
    data=json.dumps(data).encode(),
    headers={"Content-Type": "application/json", "User-Agent": "SondageBot/1.0"},
)
urllib.request.urlopen(requete)
