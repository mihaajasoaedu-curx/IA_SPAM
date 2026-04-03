
# une image python légère
FROM python:3.8-slim

# Définit le dossier de travail dans le conteneur
WORKDIR /app

# Copie les fichiers locaux dans le conteneur
COPY . .

# Installe les dépendances nécessaires pour nous là c'est le fichier requirements.txt qui contient les bibliothèques nécessaires pour notre projet "scikit-learn" dans notre cas
RUN pip install --no-cache-dir -r requirements.txt

# lance le script python qui contient notre IA
CMD [ "python","mon_ia.py" ]