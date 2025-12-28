import numpy as np
import pyautogui

def control_volume(volume_interface, vol_range, distance):
    """Calcule et applique le volume basé sur la distance des doigts."""
    # Mapping : distance de 20-200 pixels -> volume de -65 à 0 dB
    vol = np.interp(distance, [20, 200], [vol_range[0], vol_range[1]])
    volume_interface.SetMasterVolumeLevel(vol, None)
    return np.interp(distance, [20, 200], [0, 100]) # Retourne le % pour affichage

def check_slide_gesture(lm_list):
    """Déclenche une touche clavier selon la position de l'index."""
    index_tip_x = lm_list[8][1]
    # Si l'index dépasse 80% de la largeur de l'écran (vers la droite)
    if index_tip_x > 550:
        pyautogui.press('right')
        return "NEXT"
    # Si l'index est très à gauche
    elif index_tip_x < 50:
        pyautogui.press('left')
        return "PREVIOUS"
    return None