"""
PROJET 05 — HISTOIRE À TROUS (MAD LIBS)
=======================================
Objectif : demander des mots à l'utilisateur (sans lui dire pourquoi !)
puis les insérer dans une histoire drôle.

Notions utilisées : input, strip, f-strings, chaînes multi-lignes
"""

print("📖 HISTOIRE À TROUS")
print("Réponds aux questions sans réfléchir, le résultat sera surprenant !\n")

prenom = input("Un prénom : ").strip().title()
animal = input("Un animal : ").strip().lower()
adjectif = input("Un adjectif : ").strip().lower()
lieu = input("Un lieu : ").strip()
verbe = input("Un verbe à l'infinitif : ").strip().lower()
nourriture = input("Un plat : ").strip().lower()
nombre = input("Un nombre : ").strip()
cri = input("Une onomatopée (ex: Youpi) : ").strip().upper()

histoire = f"""
{'=' * 50}
       L'INCROYABLE AVENTURE DE {prenom.upper()}
{'=' * 50}

Ce matin, {prenom} s'est réveillé à côté d'un {animal} {adjectif}.
Ensemble, ils ont décidé de partir à {lieu} pour {verbe}.

En chemin, ils ont mangé {nombre} assiettes de {nourriture}.
Le {animal} a crié « {cri} ! » si fort que tout {lieu} l'a entendu.

Depuis ce jour, {prenom} ne sort plus jamais sans son {animal}.

                                    — FIN —
"""

print(histoire)

# ---------------------------------------------------------------------------
# 💡 AMÉLIORATIONS POSSIBLES :
#   1. Écrire une deuxième histoire et demander à l'utilisateur laquelle il veut (chap. 06).
#   2. Compter le nombre de mots de l'histoire finale avec len(histoire.split()).
#   3. Sauvegarder l'histoire dans un fichier texte (chap. 14).
# ---------------------------------------------------------------------------
