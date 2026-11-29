# Fondations du projet EVORIA

## Vision validée

Evoria est une expérience 3D solo, réaliste et contemplative, en vue subjective à hauteur humaine. *The First Valley* doit démontrer le potentiel visuel d’un écosystème tempéré sur Windows et macOS avant les premiers essais de restauration. Le [README](../README.md) décrit le parcours, la direction artistique et la vision à long terme.

## Principes de développement

Concentrer le travail sur un espace de taille maîtrisée, des matériaux crédibles et une lumière naturelle. Configurer les paramètres de conception sans modification du code lorsque le réglage doit être partagé. Garder des responsabilités distinctes pour l’exploration, l’environnement, l’audio, la faune et les futurs systèmes écologiques.

Les documents vivants consignent les décisions vérifiables et le niveau de validation de chaque jalon. Le [registre](ASSET_REGISTER.md) documente les droits des assets et le [rapport de validation](VALIDATION.md) suit les vérifications par plateforme.

## Journal des décisions

### 2026-11-28 — Moteur Unity et C#

Le projet utilise Unity 6 et C#. Windows et macOS constituent les plateformes visées.

### 2026-11-28 — Vue subjective et réalisme environnemental

La caméra à hauteur d’yeux et une vallée tempérée d’environ 256 × 256 m posent les bases de *The First Valley*. Le premier jalon se limite à l’inspection technique de la scène, avec les systèmes de restauration prévus plus tard.

### 2026-11-28 — Initialisation du jalon Fondation

HDRP est le pipeline exclusif d’Evoria. Le projet verrouille la version stable installée `6000.6.2f1`. Le premier profil fonctionne en rastérisation avec DirectX 12 comme API cible sur Windows. Le contrôle passe par Input System et le `CharacterController` de la scène `L_PrototypeValley`. La [présentation de l’architecture](ARCHITECTURE.md) répertorie les fichiers qui portent ces choix.

### 2026-11-29 — The First Valley devient la scène de démarrage

`L_FirstValley` prend la première place dans les scènes de build. La caméra et le soleil du prototype sont disponibles sous forme de prefabs pour reconstruire la vallée et le laboratoire d’arbres. La scène prototype est retirée et les tests de déplacement reconstruisent leurs colliders au lancement.
