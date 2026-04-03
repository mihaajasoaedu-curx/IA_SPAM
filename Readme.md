#       IA - Detecteur de spam 

Dans cette projet j'ai utiliser la bilbliothèque **Scikit-learn** pour les analyses de donnée. 
C'est minimaliste, avec un donnée si peu . 
## Arborescence de mon travail 

- .dockerignore
- Dockerfile
- mon_ia.py : c'est le fichier python pour notre ia
- Readme.md : pour les explications et à propos du projet 
- requirements.txt : Contient les dépendances . 

## Comment ça fonctionne ? 
En fait , vous devrez taper une phrase que l'ia va analyser si c'est une spam ou nom . Et l'ia vous répondrait selon les cas si c'est dans le donnée où on lui apprend ça ira mais si c'est pas le cas ça serait être une spam . 

## lancement : 
### Attention : Puisque notre mini projet n'a pas d'API ni de flask le conteneur ici est une instance de notre image . 
### Notament : créeation de l'image à partir de dockerfile 
### 'Il ne faut pas oublier le point au dernier '
```
docker build -t nom_image:tag -f Dockerfile . 
```




Au lieu de faire 
```
docker run -d --name nom_conteneur nom_image
```
fait ceci :

```
docker run -it --name nom_conteneur nom_image 
```
On n'a pas besoin de faire ```docker start  nom_conteneur ou id``` car ça se lance directe dans le terminal \
ef fait toujours ```docker container prune``` pour que vous n'auriez pas beaucoup de conteneur . 

## Fait par : 
- nom : Mihajasoa
- github : adriatianamariomihajaosoa-glitch
- email : andriatianamariomihajasoa@gmail.com



