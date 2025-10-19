import os

CHEMIN_ORIGINAL = os.path.join('collecte_donnees', 'donnees_brutes', 'prix_brut.csv')
CHEMIN_REPARE = os.path.join('collecte_donnees', 'donnees_brutes', 'prix_brut_repare.csv')

print(f"--- Début de la réparation (v3) du fichier : {CHEMIN_ORIGINAL} ---")

try:
    lignes_propres = []
    with open(CHEMIN_ORIGINAL, 'r', encoding='utf-8') as f_in:
        for ligne in f_in:
            # 1. Enlever les espaces et sauts de ligne au début/fin
            ligne_nettoyee = ligne.strip()
            
            # 2. Enlever le premier et le dernier caractère SI ce sont des guillemets
            if ligne_nettoyee.startswith('"') and ligne_nettoyee.endswith('"'):
                ligne_nettoyee = ligne_nettoyee[1:-1]
            
            lignes_propres.append(ligne_nettoyee)

    # Écrire toutes les lignes nettoyées dans le fichier temporaire
    with open(CHEMIN_REPARE, 'w', encoding='utf-8') as f_out:
        for ligne in lignes_propres:
            f_out.write(ligne + '\n')

    print(f"{len(lignes_propres)} lignes traitées et écrites dans le fichier temporaire.")

    # Remplacer l'ancien fichier par le nouveau
    os.remove(CHEMIN_ORIGINAL)
    os.rename(CHEMIN_REPARE, CHEMIN_ORIGINAL)
    
    print(f"\nSUCCÈS : Le fichier {CHEMIN_ORIGINAL} a été nettoyé et remplacé.")
    print("Vous pouvez maintenant vérifier son contenu.")

except Exception as e:
    print(f"Une erreur est survenue : {e}")
