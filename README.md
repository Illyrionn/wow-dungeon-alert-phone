# 🗡️ wow-dungeon-alert-phone

🇬🇧 [English](#-english) · 🇫🇷 [Français](#-français)

---

## 🇬🇧 English

Get a **phone notification** when your World of Warcraft dungeon group is ready (and, optionally, when you join the queue). Windows + Python + [ntfy](https://ntfy.sh).

The script looks at your screen once per second and searches for a small image (the "Enter" / "Leave queue" buttons of the dungeon-ready popup). When it finds it, it sends a push notification to your phone through ntfy. It only takes screenshots: it does not touch the game, its files or its memory.

> Not affiliated with or endorsed by Blizzard Entertainment.

### Requirements

- Windows 10 / 11
- Python 3.10 or newer
- WoW in **Windowed** or **Windowed (Fullscreen)** mode (exclusive fullscreen cannot be captured)
- A phone with the free **ntfy** app (iOS / Android)

### Installation

1. **Download the project**: click **Code → Download ZIP** on this page and unzip it (for example in `Documents\wow-notif`).
2. **Install Python** from <https://www.python.org/downloads/> and tick **"Add python.exe to PATH"** during setup.
3. **Install the dependencies**, in PowerShell:
   ```powershell
   cd "$env:USERPROFILE\Documents\wow-notif"
   python -m pip install -r requirements.txt
   ```

### Phone setup (ntfy)

1. Install the **ntfy** app and allow notifications.
2. Tap **+ → Subscribe to topic** and enter a name that only you know (letters, digits, dashes), for example `wow-dungeon-my-secret-123`. Keep the default server (`ntfy.sh`).
3. Open `wow_notif.py` with Notepad and set the **same name**:
   ```python
   NTFY_TOPIC = "wow-dungeon-my-secret-123"
   ```
   ⚠️ Anyone who knows this name can read your notifications. Pick something hard to guess and never publish it.
4. Test it:
   ```powershell
   python wow_notif.py --test
   ```
   Your phone should ring within a few seconds.

### Create the images (required, one time)

The images are not included because they come from the game interface and depend on your screen. Capture them yourself with **Windows + Shift + S**, then save them in the project folder.

| File | What to capture | Required |
|------|-----------------|----------|
| `bouton.png` | The buttons of the **"Your group is ready"** popup (**Enter** / **Leave queue**), without the background around them | ✅ Yes |
| `file.png` | The **queue eye icon** next to the minimap, or the queue status frame | Optional (queue-start alert) |

Tips:
- Take the captures with the **same resolution and UI scale** you play with.
- Keep the crop small and sharp. The popup stays about 40 seconds on screen.
- Make sure the file is really named `bouton.png` and not `bouton.png.png` (in File Explorer: **View → File name extensions**).

### Run

```powershell
cd "$env:USERPROFILE\Documents\wow-notif"
python wow_notif.py
```

Leave the PowerShell window open (you can minimize it) while you play. `Ctrl+C` stops it.

### Tuning the detection

```powershell
python wow_notif.py --scores
```

It prints two live scores between 0 and 1 (`pret` = popup, `file` = queue icon). Compare the values when the element is visible and when it is not, then adjust in `wow_notif.py`:

```python
SEUIL_PRET = 0.80   # lower it (0.70) if nothing is detected
SEUIL_FILE = 0.80   # raise it (0.90) if you get false alerts
```

### Troubleshooting

| Problem | Fix |
|---------|-----|
| `Python was not found` | Reinstall Python with **Add python.exe to PATH**, then reopen PowerShell. You can also try `py` instead of `python`. |
| No notification on `--test` | Check the topic name is identical in the app and in `wow_notif.py`, and that ntfy notifications are allowed (on Android, disable battery optimization for ntfy). |
| `Image introuvable : bouton.png` | The image is missing or misnamed (see above). |
| Popup never detected | WoW must be in windowed mode, the popup must not be hidden, and the capture must match your UI scale. Lower `SEUIL_PRET`. |
| False alerts | Use a tighter capture with text in it and raise the threshold. |

### License

MIT. See [LICENSE](LICENSE).

---

## 🇫🇷 Français

Reçois une **notification sur ton téléphone** quand ton groupe de donjon World of Warcraft est prêt (et, en option, quand tu lances une file d'attente). Windows + Python + [ntfy](https://ntfy.sh).

Le script regarde ton écran une fois par seconde et cherche une petite image (les boutons « Entrer » / « Quitter la file » de la popup « Donjon prêt »). Quand il la trouve, il envoie une notification à ton téléphone via ntfy. Il ne fait que des captures d'écran : il ne touche ni au jeu, ni à ses fichiers, ni à sa mémoire.

> Projet non affilié à Blizzard Entertainment et non approuvé par celle-ci.

### Prérequis

- Windows 10 / 11
- Python 3.10 ou plus récent
- WoW en mode **Fenêtré** ou **Fenêtré plein écran** (le plein écran exclusif ne peut pas être capturé)
- Un téléphone avec l'appli gratuite **ntfy** (iOS / Android)

### Installation

1. **Télécharge le projet** : clique sur **Code → Download ZIP** sur cette page et décompresse-le (par exemple dans `Documents\wow-notif`).
2. **Installe Python** depuis <https://www.python.org/downloads/> et coche **« Add python.exe to PATH »** pendant l'installation.
3. **Installe les dépendances**, dans PowerShell :
   ```powershell
   cd "$env:USERPROFILE\Documents\wow-notif"
   python -m pip install -r requirements.txt
   ```

### Configuration du téléphone (ntfy)

1. Installe l'appli **ntfy** et autorise les notifications.
2. Appuie sur **+ → S'abonner à un sujet** et saisis un nom que toi seul connais (lettres, chiffres, tirets), par exemple `wow-donjon-mon-secret-123`. Garde le serveur par défaut (`ntfy.sh`).
3. Ouvre `wow_notif.py` avec le Bloc-notes et mets **exactement le même nom** :
   ```python
   NTFY_TOPIC = "wow-donjon-mon-secret-123"
   ```
   ⚠️ Toute personne qui connaît ce nom peut lire tes notifications. Choisis un nom difficile à deviner et ne le publie jamais.
4. Teste :
   ```powershell
   python wow_notif.py --test
   ```
   Ton téléphone doit sonner en quelques secondes.

### Créer les images (obligatoire, une seule fois)

Les images ne sont pas fournies : elles viennent de l'interface du jeu et dépendent de ton écran. Capture-les toi-même avec **Windows + Maj + S**, puis enregistre-les dans le dossier du projet.

| Fichier | Quoi capturer | Obligatoire |
|---------|---------------|-------------|
| `bouton.png` | Les boutons de la popup **« Votre groupe est prêt »** (**Entrer** / **Quitter la file**), sans le décor autour | ✅ Oui |
| `file.png` | L'**icône en œil** près de la minicarte, ou le cadre de statut de la file | Optionnel (alerte de début de file) |

Conseils :
- Fais les captures avec la **même résolution et la même échelle d'interface** que quand tu joues.
- Garde un découpage petit et net. La popup reste environ 40 secondes à l'écran.
- Vérifie que le fichier s'appelle bien `bouton.png` et non `bouton.png.png` (dans l'Explorateur : **Affichage → Extensions de noms de fichiers**).

### Lancer

```powershell
cd "$env:USERPROFILE\Documents\wow-notif"
python wow_notif.py
```

Laisse la fenêtre PowerShell ouverte (tu peux la réduire) pendant que tu joues. `Ctrl+C` l'arrête.

### Régler la détection

```powershell
python wow_notif.py --scores
```

Il affiche en direct deux scores entre 0 et 1 (`pret` = popup, `file` = icône de file). Compare les valeurs quand l'élément est visible et quand il ne l'est pas, puis ajuste dans `wow_notif.py` :

```python
SEUIL_PRET = 0.80   # baisse-le (0.70) si rien n'est détecté
SEUIL_FILE = 0.80   # monte-le (0.90) en cas de fausses alertes
```

### Dépannage

| Problème | Solution |
|----------|----------|
| `Python was not found` | Réinstalle Python en cochant **Add python.exe to PATH**, puis rouvre PowerShell. Tu peux aussi essayer `py` à la place de `python`. |
| Pas de notification avec `--test` | Vérifie que le nom du canal est identique dans l'appli et dans `wow_notif.py`, et que les notifications ntfy sont autorisées (sur Android, désactive l'optimisation de batterie pour ntfy). |
| `Image introuvable : bouton.png` | L'image est absente ou mal nommée (voir plus haut). |
| La popup n'est jamais détectée | WoW doit être en mode fenêtré, la popup ne doit pas être masquée, et la capture doit correspondre à ton échelle d'interface. Baisse `SEUIL_PRET`. |
| Fausses alertes | Utilise une capture plus précise contenant du texte et monte le seuil. |

### Licence

MIT. Voir [LICENSE](LICENSE).
