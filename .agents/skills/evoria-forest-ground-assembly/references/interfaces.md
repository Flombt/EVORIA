# Consommer les couches à partir de leur propriétaire

| Fournisseur | Entrées utiles à l’assemblage |
|---|---|
| Terrain et NAT-07 | Surface, pente, courbure, drainage, origine, largeur praticable et limites de tuile. Employer une marge commune et garder le sol de support continu. |
| Géologie | Clé GEO, roche mère, horizon, texture et granulats, amplitude de relief, propriétés physiques et état de validation. |
| Arbres, bois mort et microdétails | Collet, enveloppe et ancrages, face de pose, taxon dominant, fenêtre saisonnière des organes et zones d’accumulation. |
| NAT-02 et NAT-04 | Empreinte de touffe ou colonie, filtre de support et masque de densité. |
| WAT et NAT-10 | Cote d’eau, ruissellement, zones saturées, mouillage, neige et temps de retour. Le profil de sol consomme leur état local. |

Pour le générateur, exposer `surface_id`, plages de pente, largeur utile en mètres, marges de mélange, IDs de composants, empreintes, paramètres de densité et exclusions. Ces libellés décrivent les données nécessaires. Réemployer les noms du [contrat GEO](../../evoria-advanced-geology-ground-engineering/references/environment/contracts.md) quand ils couvrent le besoin. Pour un raccord berge, échanger coupe et cotes avec les [interfaces WAT](../../evoria-advanced-waterways-engineering/references/ecology/aquatic-interfaces.md).

Le chemin possède une bande centrale praticable et une marge de transition. Un raccord entre tuiles utilise la même distance signée à la même référence de bord. Les champs au sol décrivent plusieurs matériaux partageant une surface commune. Des tuiles voisines doivent retrouver les mêmes hauteurs, masques et paramètres de joint. Les grains et feuilles réemploient leurs prototypes, avec des regroupements d’instances adaptés au coût.
