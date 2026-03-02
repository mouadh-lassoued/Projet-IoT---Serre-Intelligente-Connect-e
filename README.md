# Projet IoT - Serre Intelligente Connectée

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.8+-green)
![MQTT](https://img.shields.io/badge/MQTT-Mosquitto-orange)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

## 📋 Table des matières
- [Description du projet](#description-du-projet)
- [Architecture](#architecture)
- [Prérequis](#prérequis)
- [Installation](#installation)
- [Structure du projet](#structure-du-projet)
- [Configuration](#configuration)
- [Composants du système](#composants-du-système)
  - [Capteurs](#capteurs)
  - [Actionneurs](#actionneurs)
  - [Contrôleur central](#contrôleur-central)
- [Règles métier](#règles-métier)
- [Tests et validation](#tests-et-validation)
- [Dashboards](#dashboards)
- [Bonnes pratiques implémentées](#bonnes-pratiques-implémentées)
- [Auteurs](#auteurs)

## 🌱 Description du projet

Ce projet consiste en le développement d'un système IoT complet pour le monitoring et le contrôle automatique d'une serre agricole intelligente. Il combine des capteurs, des actionneurs, un contrôleur intelligent avec règles métier, et une visualisation en temps réel.

**Niveau :** 2ème année LSI  
**Année universitaire :** 2025-2026  
**Institut :** Institut Supérieur des Sciences Appliquées et de Technologie de Sousse

## 🏗 Architecture

Le système suit une architecture en 3 couches :
┌─────────────────────────────────────────────────────────┐
│ COUCHE APPLICATION (Dashboard) │
│ • Visualisation temps réel │
│ • Alertes │
│ • Historique │
└─────────────────────┬───────────────────────────────────┘





│ (Subscribe/Publish)





┌─────────────────────┴───────────────────────────────────┐
│ COUCHE EDGE (Contrôleur Central) │
│ • Agrégation données │
│ • Règles métier │
│ • Publication commandes │
│ • Logging │
└─────────────────────┬───────────────────────────────────┘




│ (MQTT Broker)






┌──────────┴──────────┐
↓ ↓
┌──────────────────┐ ┌──────────────────┐
│ COUCHE PERCEPTION│ │COUCHE ACTIONNEURS│
│ (Capteurs) │ │ │
│ • Temp sol │ │ • Irrigation │
│ • Humidité air │ │ • Éclairage │
│ • Luminosité │ │ │
│ • Niveau eau │ │ │
└──────────────────┘ └──────────────────┘






## 📦 Prérequis





- **Python** 3.8 ou supérieur
- **Mosquitto** (broker MQTT)
- **Node-RED** (optionnel, pour dashboard)
- **ThingsBoard** (optionnel, pour dashboard avancé)
- Bibliothèques Python : `paho-mqtt`

## 🔧 Installation

1. **Cloner le repository**
   ```bash
   git clone https://github.com/votre-username/greenhouse-iot.git
   cd greenhouse-iot

## Démarrer le broker MQTT

bash
# Windows
& "C:\Program Files\mosquitto\mosquitto.exe" -v

# Linux/Mac
mosquitto -v
