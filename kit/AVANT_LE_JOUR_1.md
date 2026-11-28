# À faire AVANT le jour 1 (30 min, chez vous)

> Projet TechStock – Développement en Python – EPSI TLS. Arrivez au TD avec un poste prêt : chaque minute d'installation en séance est une minute de code en moins.

## 1. Installer les outils

| Outil | Vérification dans un terminal |
|---|---|
| Python 3.10 ou plus (cocher « Add Python to PATH ») | `python --version` (ou `py --version`) |
| VS Code + extension « Python » (Microsoft) | ouvrir un fichier `.py` |
| Git | `git --version` |
| DB Browser for SQLite (ou extension VS Code « SQLite Viewer ») | ouvrir l'application |
| Un compte GitHub | se connecter sur github.com |

## 2. Préparer le projet

1. Dézippez le kit et ouvrez le dossier `techstock/` dans VS Code (Fichier → Ouvrir le dossier).
2. Dans le terminal de VS Code (PowerShell) :

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m pytest
```

Si PowerShell refuse l'activation : `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, puis recommencez.

**Résultat attendu :** pytest se lance et les tests **échouent** (`NotImplementedError`). C'est normal : c'est vous qui allez écrire le code.

3. Configurez Git (une seule fois) :

```powershell
git config --global user.name "Prénom Nom"
git config --global user.email "votre-email-github"
```

## 3. Vérifier

- [ ] `python --version` affiche 3.10 ou plus
- [ ] `(.venv)` apparaît au début de la ligne du terminal
- [ ] `python -m pytest` se lance (même si les tests échouent)
- [ ] `git --version` fonctionne, je peux me connecter à GitHub
- [ ] DB Browser for SQLite s'ouvre

En cas de problème, notez le message d'erreur exact : il sera traité dans les 15 premières minutes du TD.
