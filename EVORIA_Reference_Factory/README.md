# EVORIA Reference Factory

L’atelier tourne sur le poste Windows et conserve ses modèles, sa file et ses images dans son dossier de travail. Les deux services écoutent sur l’interface locale. La génération utilise ComfyUI et les poids stockés dans Models.

## Installer depuis le dépôt

Sur Windows avec un GPU NVIDIA compatible CUDA 13, utiliser PowerShell avec Git et uv disponibles. Le script d’installation installe ComfyUI et Python dans le dossier de la Factory, puis vérifie les poids de Z-Image Turbo. Le paramètre `-Complements` ajoute INT8 et FLUX.2 Klein. Les téléchargements initiaux nécessitent Internet.

```powershell
.\INSTALL_FACTORY.ps1
```

Les modèles, l’environnement Python, les images, SQLite et les journaux restent dans l’installation locale.

## Démarrer et piloter

- [START_FACTORY.bat](START_FACTORY.bat) ouvre le [tableau de bord](http://127.0.0.1:8765/). La galerie conserve ses miniatures dans Cache.
- [START_NIGHT_PRODUCTION.bat](START_NIGHT_PRODUCTION.bat) vérifie le secteur, le GPU et le disque, puis demande de confirmer le démarrage. La file SQLite conserve les tâches de chaque session.
- [PAUSE_PRODUCTION.bat](PAUSE_PRODUCTION.bat) demande une pause après l’image en cours. [RESUME_PRODUCTION.bat](RESUME_PRODUCTION.bat) reprend les tâches restantes. [STOP_FACTORY.bat](STOP_FACTORY.bat) ferme les services EVORIA après l’image en cours.
- [RUN_BENCHMARK.bat](RUN_BENCHMARK.bat) crée un lot de mesure sur le chêne. Les rapports et la télémétrie se trouvent dans Benchmarks.
- [OPEN_GALLERY.bat](OPEN_GALLERY.bat) ouvre les images générées. Les actions Conserver, Sélectionner, À examiner et Rejeter modifient le classement en gardant le fichier.
- [EXPORT_REFERENCES.bat](EXPORT_REFERENCES.bat) crée des planches et des index Markdown dans Exports. Les images sont transmises à Blender ou Claude selon le choix de l’utilisateur.

Le processus est détaché de la fenêtre de lancement. Pendant une session, Windows reçoit une demande temporaire pour garder le système éveillé. Le verrouillage et l’extinction de l’écran restent disponibles. La perte du secteur, le seuil disque ou une température élevée peuvent suspendre la file. Les rapports de session arrivent dans Reports.

## Réglages actuels

NIGHT_PRODUCTION alterne une image par essence. Chaque essence commence par les familles sans référence. Aux 6 800 tâches des 17 essences principales s’ajoutent les vues qui complètent le benchmark du chêne pédonculé. Le formulaire Nouveau lot présélectionne le catalogue complet, le modèle Z-Image Turbo NVFP4 et le profil QUALITY.

| Profil | Usage | Réglages |
|---|---|---|
| FAST | Production proche de 1 Mpx | 832 × 1 216, 1 216 × 832 ou 1 024 × 1 024, 8 étapes |
| QUALITY | Production nocturne actuelle | 960 × 1 344, 1 344 × 960 ou 1 152 × 1 152, 10 étapes |
| ULTRA | Agrandissement sélectif des références retenues | 2 048 ou 4 096 pixels sur le bord long, rééchantillonnage Lanczos |

La production continue traite la file jusqu’à son terme sur secteur, avec un quota de 25 Gio. La Factory ajuste la cadence entre les images à partir des mesures du GPU. Elle attend un retour sous le seuil de reprise lorsque le GPU est encore chaud au moment de lancer l’image suivante. Les limites se règlent dans Paramètres ou dans [factory.json](Config/factory.json).

## Images, prompts et provenance

Les PNG et leurs JSON sont rangés par taxon, catégorie et structure, dans Library pour les lots de production et dans Benchmarks pour le chêne. Le JSON conserve le prompt, la seed, le graphe, les versions et les empreintes des poids. Les cahiers botaniques d’Evoria alimentent les 18 profils de Species. Les cadrages et les quotas par catégorie se lisent dans Prompt_Library. Le manglier rouge privilégie les racines et le milieu tidal pour son quota de microhabitats.

Le contrôle automatique vérifie l’intégrité, les dimensions, les doublons et certains défauts techniques. Les références foliaires et reproductives passent en vérification anatomique. La sélection automatique favorise des sujets et des cadrages variés. Les photos authentiques servent à confirmer les critères diagnostiques.

## Modèles complémentaires

FLUX.2 Klein 4B FP8 est installé avec l’encodeur partagé et un VAE distinct. Le graphe propose la génération et la variation à partir d’une image locale. Son exécution GPU reste à valider. Le premier benchmark utilise les versions NVFP4 et INT8 ConvRot de Z-Image Turbo.

LM Studio réutilise Gemma 4 E4B et son projecteur, en mode CPU. Le script Scripts/local_analysis.py propose les commandes review et prompt pour des lots locaux. Exécuter ces opérations entre deux sessions de génération. Le moteur initialise ses prompts à partir des profils Evoria et peut enrichir les nouveaux lots avec les brouillons présents dans Prompt_Library/Drafts. Les résultats multimodaux restent indicatifs.

Le projet de collecte depuis des fonds photographiques est décrit dans [Real_References](Real_References/README.md). L’état des vérifications se trouve dans [VALIDATION.md](Reports/VALIDATION.md).
