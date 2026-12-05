# Relevé de performance lumière

Utiliser ce gabarit pour une mesure en environnement demandée.

- Build/révision et scène, Unity et package, API et pilote.
- CPU/GPU, RAM/VRAM, profil d’alimentation, mode GPU et température.
- Résolutions de sortie et interne, upscaler, VSync/cap, qualité et options par passe.
- État, ID LGT, seed et révision, trajet et cadence, durée de préchauffage, nombre de répétitions.
- Outils de mesure, acquisition et période stabilisée. Isoler chargements et warmup. Joindre les traces.

| Capture | CPU main/render p50, p95 (ms) | GPU p50, p95 (ms) | VRAM stable/pic | Passe ou goulot | Limite de qualité observée |
|---|---|---|---|---|---|
| Référence | | | | | |
| Variante | | | | | |

Reporter durée, nombre de trames et différences de stabilité pour chaque répétition. Noter la résolution interne réellement observée et toute mesure indisponible. Justifier la décision avec les critères de la [qualité](../../references/quality-performance.md).
