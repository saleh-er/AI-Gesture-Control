## 📝 Description du Projet

**Hand Gesture Control Hub** est une application de vision par ordinateur qui transforme votre main en interface de contrôle pour votre ordinateur. 

Grâce au Deep Learning et au suivi des points de repère de la main (Hand Landmarks), ce projet permet de s'affranchir de la souris et du clavier pour des tâches quotidiennes :
* 🔊 **Contrôle du Volume** : Ajustez le volume sonore de Windows en pinçant simplement le pouce et l'index (la distance entre les doigts définit le niveau sonore).
* 📑 **Navigateur de Présentation** : Passez vos slides PowerPoint ou vos photos d'un simple geste de la main dans l'air.

### ✨ Fonctionnalités Techniques
* **Tracking 21 points** : Suivi précis des articulations de la main via Google MediaPipe.
* **Mapping Dynamique** : Transformation des coordonnées pixels en niveaux de décibels (dB) via NumPy.
* **Interaction Système** : Communication directe avec les APIs audio de Windows via Pycaw.
* **Robustesse** : Gestion optimisée des importations pour assurer la compatibilité avec Python 3.11 sur Windows.

### 🛠️ Stack Technique
* **Langage** : Python 3.11
* **Vision** : OpenCV, MediaPipe
* **Automation** : PyAutoGUI (simulation clavier)
* **Audio** : Pycaw (système Windows)