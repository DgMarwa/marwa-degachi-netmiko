#!/usr/bin/env python3

from netmiko import ConnectHandler
import datetime

def acces_netmiko():
    # Paramètres d'accès au Cisco IOS-XE Sandbox (C8000V)
    cisco_device = {
        'device_type': 'cisco_ios',
        'host': 'sandbox-iosxe-latest-1.cisco.com',   # Sandbox toujours disponible
        'username': 'admin',
        'password': 'C1sco12345',
        'port': 22,
        'secret': 'C1sco12345',        # enable password
        'session_log': 'netmiko_session.log',  # log optionnel
    }

    print(f"[{datetime.datetime.now()}] Connexion au routeur Cisco C8000V (sandbox)...")

    try:
        connection = ConnectHandler(**cisco_device)
        connection.enable()

        # A — Afficher la date et heure du routeur
        print("\n=== Date et heure du routeur (show clock) ===")
        clock = connection.send_command("show clock")
        print(clock)

        # B — Récupérer et sauvegarder les interfaces
        print("\n=== Récupération des interfaces ===")
        interfaces = connection.send_command("show ip interface brief")
        with open("interfaces.txt", "w", encoding="utf-8") as f:
            f.write("=== Interfaces du routeur Cisco C8000V ===\n")
            f.write(f"Horodaté le : {datetime.datetime.now()}\n\n")
            f.write(interfaces)
        print("Fichier 'interfaces.txt' créé avec succès !")

        connection.disconnect()
        print("\nDéconnexion réussie.")

    except Exception as e:
        print(f"Erreur : {e}")

# Exécution principale
if __name__ == "__main__":
    print("Hello, Git!")
    acces_netmiko()
def dire_salut():
print("Salut, Git!")
dire_salut()
