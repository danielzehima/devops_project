X
import os
import datetime

# --- Variables de Configuration ---
# C'est une bonne pratique de centraliser les chemins et noms importants
LOG_DIR = "app_logs"
LOG_FILE = os.path.join(LOG_DIR, "execution.log")

def creer_dossier_log():
    """
    Vérifie si le dossier de log existe et le crée si nécessaire.
    """
    print(f"Vérification du dossier de log : '{LOG_DIR}'...")
    
    # os.path.exists(LOG_DIR) vérifie si le chemin existe.
    if not os.path.exists(LOG_DIR):
        try:
            # os.makedirs crée le dossier.
            os.makedirs(LOG_DIR)
            print(f"✅ Dossier '{LOG_DIR}' créé avec succès.")
        except Exception as e:
            print(f"❌ Erreur lors de la création du dossier : {e}")
            # Quitte le script si on ne peut pas créer le dossier.
            exit(1)
    else:
        print(f"➡️ Le dossier '{LOG_DIR}' existe déjà.")

def ecrire_log(message):
    """
    Ajoute un message daté au fichier de log.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_line = f"[{timestamp}] {message}"
    
    try:
        # 'a' signifie 'append' (ajouter), pour ne pas écraser le contenu existant.
        with open(LOG_FILE, 'a') as f:
            f.write(log_line + "\n")
        print(f"✅ Ligne de log ajoutée à '{LOG_FILE}'.")
    except Exception as e:
        print(f"❌ Erreur lors de l'écriture du log : {e}")

def executer_tache_principale():
    """
    La fonction principale du script.
    """
    print("\n--- Début de l'exécution du script DevOps ---")
    
    # 1. Vérification/Création du dossier de log
    creer_dossier_log()
    
    # 2. Enregistrement de l'événement de démarrage
    ecrire_log("Le script a démarré son exécution.")
    
    # 3. Simulation d'une tâche
    print("... Tâche simulée en cours : Exécution des salutations...")
    ecrire_log("Tâche 'Salutations' terminée.")
    
    print("\n👋 Bonjour ! Votre script Python pour DevOps a bien géré son environnement. 🎉")
    print("--- Fin de l'exécution ---")


if __name__ == "__main__":
    executer_tache_principale()
