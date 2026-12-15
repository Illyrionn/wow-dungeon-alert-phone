"""
Notifications téléphone pour WoW (via ntfy) :
  1. quand tu LANCES une file d'attente de donjon  (image : file.png)
  2. quand le donjon est PRÊT                      (image : bouton.png)

Le script regarde ton écran toutes les secondes et cherche ces images.

Usage :
    python wow_notif.py --test     # envoie une notif de test
    python wow_notif.py            # lance la surveillance
    python wow_notif.py --scores   # affiche en direct les scores de détection
                                   # (pratique pour régler les seuils)
"""

import argparse
import sys
import time
from pathlib import Path

import cv2
import mss
import numpy as np
import requests

# ---------------------------------------------------------------- RÉGLAGES --
NTFY_TOPIC = "wow-donjon-CHANGE-MOI-12345"

DOSSIER = Path(__file__).parent
IMG_PRET = DOSSIER / "bouton.png"   # popup "Donjon prêt" (obligatoire)
IMG_FILE = DOSSIER / "file.png"     # icône / cadre "en file d'attente" (optionnel)

SEUIL_PRET = 0.80       # 0.0 à 1.0 : plus haut = plus strict
SEUIL_FILE = 0.80
INTERVALLE = 1.0        # secondes entre deux captures d'écran

PAUSE_PRET = 60         # secondes avant de pouvoir renotifier "donjon prêt"
CONFIRMATIONS_FILE = 2  # nb de détections d'affilée avant de notifier la file
ABSENCE_FILE = 15       # secondes sans voir l'icône avant de considérer la file terminée
# -----------------------------------------------------------------------------


def envoyer_notif(titre: str, message: str, priorite: str = "default", tag: str = "bell") -> bool:
    try:
        r = requests.post(
            f"https://ntfy.sh/{NTFY_TOPIC}",
            data=message.encode("utf-8"),
            headers={
                "Title": titre.encode("utf-8"),
                "Priority": priorite,
                "Tags": tag,
            },
            timeout=10,
        )
        r.raise_for_status()
        return True
    except Exception as e:  # noqa: BLE001
        print(f"[!] Échec de l'envoi de la notification : {e}")
        return False


def charger_image(chemin: Path, obligatoire: bool):
    if not chemin.exists():
        if obligatoire:
            print(f"[!] Image introuvable : {chemin.name}")
            print("    Voir LISEZMOI.txt pour la créer.")
            sys.exit(1)
        return None
    img = cv2.imread(str(chemin), cv2.IMREAD_GRAYSCALE)
    if img is None:
        print(f"[!] Impossible de lire {chemin.name} (fichier image invalide).")
        if obligatoire:
            sys.exit(1)
    return img


def meilleur_score(gris, template) -> float:
    if template is None:
        return 0.0
    th, tw = template.shape[:2]
    if gris.shape[0] < th or gris.shape[1] < tw:
        return 0.0
    res = cv2.matchTemplate(gris, template, cv2.TM_CCOEFF_NORMED)
    return float(res.max())


def surveiller(afficher_scores: bool = False):
    tpl_pret = charger_image(IMG_PRET, obligatoire=True)
    tpl_file = charger_image(IMG_FILE, obligatoire=False)

    if tpl_file is None:
        print("[i] file.png absent : seule la notification 'donjon prêt' est active.")

    derniere_notif_pret = 0.0
    en_file = False          # une file est-elle déjà signalée ?
    vu_file_consecutif = 0   # détections d'affilée de l'icône de file
    derniere_vue_file = 0.0

    print("Surveillance lancée. Ctrl+C pour arrêter.")
    print(f"Canal ntfy : {NTFY_TOPIC}")

    with mss.mss() as sct:
        while True:
            try:
                capture = np.array(sct.grab(sct.monitors[0]))  # tous les écrans
                gris = cv2.cvtColor(capture, cv2.COLOR_BGRA2GRAY)
                maintenant = time.time()

                score_pret = meilleur_score(gris, tpl_pret)
                score_file = meilleur_score(gris, tpl_file)

                if afficher_scores:
                    print(f"pret={score_pret:.2f}  file={score_file:.2f}")

                # --- 1) Donjon prêt ---------------------------------------
                if score_pret >= SEUIL_PRET and maintenant - derniere_notif_pret > PAUSE_PRET:
                    print(f"[{time.strftime('%H:%M:%S')}] Donjon prêt ! (score {score_pret:.2f})")
                    if envoyer_notif(
                        "Donjon prêt !",
                        "Ta file WoW a trouvé un groupe. Reviens vite !",
                        priorite="urgent",
                        tag="crossed_swords",
                    ):
                        derniere_notif_pret = maintenant

                # --- 2) File d'attente lancée -----------------------------
                if tpl_file is not None:
                    if score_file >= SEUIL_FILE:
                        vu_file_consecutif += 1
                        derniere_vue_file = maintenant
                        if not en_file and vu_file_consecutif >= CONFIRMATIONS_FILE:
                            print(f"[{time.strftime('%H:%M:%S')}] File lancée (score {score_file:.2f})")
                            if envoyer_notif(
                                "File d'attente lancée",
                                "Tu es en file pour un donjon.",
                                priorite="default",
                                tag="hourglass_flowing_sand",
                            ):
                                en_file = True
                    else:
                        vu_file_consecutif = 0
                        # La file est considérée terminée après un moment sans l'icône
                        if en_file and maintenant - derniere_vue_file > ABSENCE_FILE:
                            en_file = False
                            print(f"[{time.strftime('%H:%M:%S')}] File terminée / annulée.")

            except KeyboardInterrupt:
                raise
            except Exception as e:  # noqa: BLE001
                print(f"[!] Erreur : {e}")

            time.sleep(INTERVALLE)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--test", action="store_true", help="envoie une notification de test")
    parser.add_argument("--scores", action="store_true", help="affiche les scores de détection en direct")
    args = parser.parse_args()

    if args.test:
        ok = envoyer_notif("Test WoW", "Si tu vois ça, les notifications fonctionnent !")
        print("Notification envoyée." if ok else "Échec.")
        return

    try:
        surveiller(afficher_scores=args.scores)
    except KeyboardInterrupt:
        print("\nArrêté.")


if __name__ == "__main__":
    main()
