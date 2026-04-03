from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Données d'entraînement simplifiées
data =["Gagnez de l'argent rapidement","Réunio à 10h", "Offre exclusive gratuite", "Salut tu vas bien ?"]
labels = ["Spam", "ham", "Spam", "ham"]

# Préparation du modèles
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(data)
model = MultinomialNB()
model.fit(X, labels)

def predire(texte):
    text_X = vectorizer.transform([texte])
    prediction = model.predict(text_X)

# Test de la fonction de prédiction
    return prediction[0]
'''test_text = "Gagnez de l'argent facilement"
resultat = predire(test_text)
print(f"Le message '{test_text}' est classé comme : {resultat}")'''

if __name__ == "__main__":
    message = input("Entrez un message à classer (Spam ou ham): ")
    resultat = predire(message)
    print(f"le message '{message} est classé comme : {resultat}")
    