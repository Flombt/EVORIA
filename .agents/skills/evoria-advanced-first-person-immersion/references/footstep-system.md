# Pas, contact et matière

## Synchroniser avec la locomotion

Le moteur fournit déplacement tangent réellement résolu, support, phase au sol et vitesse de contact. L’horloge des appuis transforme la distance en franchissements de longueurs de pas. Un événement de contact donne côté, temps, position monde et surface si elle est connue. Partage cet événement entre bob, son, projections et trace facultative. Les mouvements secondaires désactivés laissent les sons et la locomotion disponibles. [Phase de pas](head-bobbing.md)

Si plusieurs appuis franchissent leur seuil dans un tick, calcule leur ordre et leurs temps dans l’intervalle. Limite les déclenchements audio regroupés après une longue latence. Sous le seuil de déplacement réellement mesurable, à l’arrêt contre un mur ou en l’air, aucun nouvel appui de marche ne se cumule. Une téléportation réinitialise le point de mesure. Pour un atterrissage, publie un contact distinct avec vitesse verticale précontact et support.

## Résoudre les matières et le son

| Surface | Choix de banque et modulation |
|---|---|
| Terre sèche ou humide | Attaque et densité de grains, niveau et résonance selon humidité de surface |
| Herbe et feuilles mortes | Bruits doux ou froissements, couches d’herbe ou litière choisies selon le support réellement traversé |
| Gravier et roche | Granularité ou attaque courte distincte, variation par vitesse et contact |
| Bois et sable | Résonance structurelle pour le bois, déplacement plus amorti pour le sable |
| Neige, boue et eau | Craquement, adhérence ou éclaboussure selon état, profondeur et force d’appui |

Obtiens l’identifiant de surface à partir d’un profil ou du Terrain courant, avec un repli pour les matériaux sans correspondance. Ajoute l’humidité et la profondeur effectives si les producteurs les publient. Si deux couches se succèdent rapidement, stabilise le support à l’échelle d’un appui. Pour des sons de couche mixte, limite le nombre de voix et le TTL des effets. Utilise une graine par appui, plusieurs clips et des variations de volume et de hauteur bornées. Garde la mesure et le cadrage constants pour comparer les banques. Les ressources audio suivent le registre des assets du projet. [Terrain](terrain-adaptation.md) · [Registre des ressources](../../../../docs/ASSET_REGISTER.md)

Teste une traversée droite de 10 m sur deux matières, un arrêt contre une paroi, une pente et une entrée peu profonde. Consigne nombre de pas, distance relative, type de pas, son perçu et délais. Si un échantillon manque, confirme que le déplacement et les autres effets fonctionnent. Vérifie quelques pas en marche, course, accroupi et atterrissage, puis l’option de désactivation audio corporelle. [Son spatial](spatial-audio.md) · [Laboratoire](validation-benchmarks.md)
