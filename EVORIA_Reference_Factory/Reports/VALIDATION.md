# Validation EVORIA Reference Factory

## Poste et installation

Windows 11, Intel Core Ultra 7 255HX, 31,4 Gio de RAM utilisable. La RTX 5070 Ti Laptop GPU dispose de 12 227 Mio de VRAM, du pilote 621.24 et de la capacité CUDA 12.0. PyTorch 2.12.1+cu130 a exécuté une multiplication de matrices sur sm_120. Python 3.13.18 est isolé dans la Factory. ComfyUI v0.46.0 utilise CUDA 13.0, le chargement dynamique de VRAM et des nœuds natifs. Les poids installés ont été vérifiés par taille et SHA-256.

Sources officielles [ComfyUI](https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.46.0), [PyTorch](https://pytorch.org/get-started/previous-versions/), [Z-Image Turbo](https://docs.comfy.org/tutorials/image/z-image/z-image-turbo), [poids Comfy-Org](https://huggingface.co/Comfy-Org/Z-Image-Turbo) et [FLUX.2 Klein 4B FP8](https://huggingface.co/black-forest-labs/FLUX.2-klein-4b-fp8).

## Génération et mesures

- Premier démarrage à froid de ComfyUI mesuré en 44,82 s. Première image du chêne, chargement initial des poids compris, en 25,063 s. [PNG](../Benchmarks/OAK_GPU_SMOKE.png)
- 25 images du chêne sur six familles anatomiques, avec comparaison de dimensions, pas et quantification. FAST NVFP4 à chaud a une médiane de 5,35 s sur 17 mesures. Les trois essais QUALITY NVFP4, autour de 1,3 Mpx et 10 étapes, ont pris 7,87 à 8,30 s. Pic de VRAM échantillonné à 11 122 Mio. [Benchmark et relevés](../Benchmarks/session-b33985d4f56b.md)
- Lot sur les cinq essences prioritaires. 60 PNG en 332,97 s, sans échec de génération, avec un pic GPU échantillonné de 80,72 °C et deux reprises après refroidissement. [Rapport de stabilité](session-b01663963faf.md)
- Les sorties, les fichiers JSON, la progression SQLite, les alertes de température et l’affichage des miniatures ont été observés en conditions réelles. Les générations sont conservées après la fin du processus de lancement.
- L’échantillon visuel a révélé des confusions foliaires. Les prompts d’organe de NIGHT_PRODUCTION incluent désormais davantage de traits diagnostiques issus des cahiers. Les feuilles et les structures reproductrices sont soumises à une vérification anatomique.

## Production nocturne

Le profil QUALITY utilise 960 × 1 344, 1 344 × 960 ou 1 152 × 1 152 à 10 étapes, avec deux secondes de repos entre les images. L’estimation de 2 230 images sur huit heures applique une marge de 20 % au temps de mesure conservateur de 8,30 s, auquel s’ajoute le repos. La capacité sur une session entière dépend des limites thermiques et du temps effectivement disponible.

Le service est lancé sur secteur avec 6 800 tâches persistées. La session est plafonnée à 8 h, 2 700 images et 12 Gio. L’arrêt sur erreur conserve les tâches restantes.

- Le 29 novembre à 17 h 16, 9 PNG QUALITY validés, sans échec, à 10,4 s environ entre sorties. GPU à 70,4 °C au relevé et intégrité SQLite vérifiée. [Premières références](Premieres_references.jpg)
- Trois planches du chêne exportées et relues. [Index](../Exports/20261129-171606-079393/README.md)

## Vérifications complémentaires

Un exemple a été analysé avec succès par Gemma 4 E4B à partir d’une image réelle de la galerie. Un second résultat JSON tronqué a été écarté. La qualification du modèle FLUX.2, le test d’interruption forcée et l’essai de huit heures restent à effectuer. La comparaison SDXL et la collecte photographique sont différées.
