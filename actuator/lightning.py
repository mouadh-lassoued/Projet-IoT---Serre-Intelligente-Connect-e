"""
Actionneur Éclairage - Serre Intelligente
Objectif :
- Recevoir commandes MQTT (ON / OFF)
- Simuler l'éclairage
- Publier son état (retained)
- Utiliser QoS critique pour les commandes importantes
"""

import sys
sys.path.append('..')

import time
import paho.mqtt.client as mqtt
from config import (
    BROKER_HOST,
    BROKER_PORT,
    BROKER_KEEPALIVE,
    QOS_CRITICAL,
    RETAIN_STATE,
    TOPICS
)

# État interne
lighting_state = "OFF"

def on_connect(client, userdata, flags, rc):
    """Callback de connexion au broker MQTT"""
    if rc == 0:
        print("✅ Éclairage connecté au broker MQTT")
        client.subscribe(
            TOPICS["actuators"]["lighting"]["cmd"],
            qos=QOS_CRITICAL
        )
        print("📡 Abonné au topic commande éclairage")
        publish_state(client)
    else:
        print("❌ Échec connexion MQTT")

def on_message(client, userdata, msg):
    """Callback de réception de commande"""
    global lighting_state
    payload = msg.payload.decode().strip().upper()
    print(f"\n📩 Commande reçue : {payload}")

    if payload not in ["ON", "OFF"]:
        print("⚠️ Commande invalide (utiliser ON ou OFF)")
        return

    if payload != lighting_state:
        lighting_state = payload
        simulate_lighting(lighting_state)
        publish_state(client)
    else:
        print("ℹ️ État déjà actif, aucune action")

def simulate_lighting(state):
    """Simulation de l'éclairage"""
    if state == "ON":
        print("\n💡 ÉCLAIRAGE ALLUMÉ")
        print("☀️ Lumière artificielle activée")
        time.sleep(1)
        print("🌱 Photosynthèse assistée\n")
    else:
        print("\n🌙 ÉCLAIRAGE ÉTEINT")
        print("🌱 Période d'obscurité\n")

def publish_state(client):
    """Publication de l'état avec RETAIN"""
    client.publish(
        TOPICS["actuators"]["lighting"]["state"],
        lighting_state,
        qos=QOS_CRITICAL,
        retain=RETAIN_STATE
    )
    print(f"📤 État publié : {lighting_state}")

def main():
    """Programme principal"""
    client = mqtt.Client(client_id="lighting_actuator")
    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(
        BROKER_HOST,
        BROKER_PORT,
        BROKER_KEEPALIVE
    )
    print("🚀 Actionneur éclairage en attente de commandes...\n")
    client.loop_forever()

if __name__ == "__main__":
    main()