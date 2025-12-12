# -------------------------------------------------------------------------
# FICHIER .GITIGNORE GÉNÉRIQUE ET COMPLET
# Adapté pour la plupart des environnements et systèmes d'exploitation.
# -------------------------------------------------------------------------

### Fichiers et Dossiers de Build (Générés) ###
#############################################

# Dossiers de sortie de compilation courants
/build
/dist
/out
/target
/bin

# Logs et Données Temporaires
*.log
npm-debug.log*
yarn-debug.log*
yarn-error.log*
.coverage/
.temp/
tmp/
*.tmp

# Fichiers de dépendances générales
# (Décommenter seulement si vous ne voulez pas les commiter)
# /node_modules
# /vendor

### Systèmes d'exploitation et Éditeurs de Code/IDE ###
#####################################################

# MacOS
.DS_Store
.AppleDouble
.LSOverride

# Windows
Thumbs.db
ehthumbs.db
Desktop.ini

# Linux
*~
.#*

# Visual Studio Code (VS Code)
.vscode/
# Mais vous pouvez vouloir garder settings.json (décommentez la ligne ci-dessous si c'est le cas)
# !.vscode/settings.json
# !.vscode/extensions.json
.history/

# JetBrains IDEs (IntelliJ, PyCharm, WebStorm, etc.)
.idea/
*.iws
*.iml
*.ipr

# Sublime Text
*.sublime-project
*.sublime-workspace

# Vim
*.swp
*.bak
*~
.vimrc.local

### Fichiers de Configuration Sensibles (Secrets) ###
####################################################

# Fichiers d'environnement
# Contiennent des clés d'API, des mots de passe de base de données, etc.
# NE JAMAIS COMMITER CES FICHIERS !
.env
.env.*
*.env

# Fichiers de clés
*.key
*.pem

### Autres Fichiers Générés Communs ###
######################################

# Fichiers de packagement (Zip, Tar, etc.)
*.zip
*.tar.gz
*.rar
*.7z

# Fichiers d'images (si elles sont trop volumineuses et doivent être stockées ailleurs)
# *.jpg
# *.jpeg
# *.png
# *.gif