import pywhatkit
import schedule
import time
from datetime import datetime

def envoyer_message_whatsapp():
    # Numéro du destinataire (avec l'indicatif pays, exemple : +145789354)
    numero_destinataire = "+22893036351"  # Remplacez par le vrai numéro

    # Note: pywhatkit utilise votre session WhatsApp Web ouverte
    message = "Bonjour ! 😊 Passez une excellente journée !"

    # Heure et minute actuelles + 1 minute pour éviter l'envoi immédiat
    maintenant = datetime.now()
    heure = maintenant.hour
    minute = maintenant.minute + 1

    try:
        # Envoyer le message
        pywhatkit.sendwhatmsg(numero_destinataire, message, heure, minute)
        print(f"Message envoyé à {numero_destinataire} à {heure}:{minute}")
    except Exception as e:
        print(f"Erreur lors de l'envoi : {e}")

# Planifier l'envoi tous les jours à 8h du matin
schedule.every().day.at("12:23").do(envoyer_message_whatsapp)

print("Programme démarré - En attente de l'heure planifiée...")

# Boucle infinie pour exécuter les tâches planifiées
while True:
    schedule.run_pending()
    time.sleep(1)