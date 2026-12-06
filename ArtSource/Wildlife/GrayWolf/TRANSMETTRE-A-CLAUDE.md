# Transmettre la préparation à Claude

## Charger le skill

- **Claude Code.** Place le dossier `loup-realiste-blender` dans `.claude/skills/` à la racine de ton projet, puis invoque `/loup-realiste-blender`. Lance Claude Code dans un environnement qui peut écrire dans le projet et exécuter Blender. [Documentation Claude Code](https://code.claude.com/docs/en/skills)
- **Claude avec import de skills.** Importe `loup-realiste-blender.zip` si la fonction Skills est disponible dans ton interface. L’exécution du projet nécessite une session qui a accès à Blender et aux fichiers de sortie. [Import de skills dans Claude](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

## Message à envoyer quand tu voudras lancer la production

> Utilise le skill `loup-realiste-blender` et ses références. Produis un loup gris adulte de Yellowstone en pelage d’hiver dans Blender. Modélise le corps nu à l’échelle à partir des repères osseux, confronte la tête aux mesures des crânes et valide les volumes du maillage dans les poses de contrôle avant le toilettage. Respecte les couleurs du sujet retenu. Couvre toutes les zones pileuses avec un sous-poil dense et des poils de garde, anime tout le corps et fais réagir les poils aux mouvements et aux appuis. Livre `loup-gris-yellowstone.blend` avec les repères de contrôle, le rig, les actions, le pelage éditable et les données de lecture. Valide les allures, l’ancrage des poils et la réouverture du fichier selon la liste du skill. Fais les contrôles dans la vue 3D et attends ma demande pour lancer un rendu.

La demande actuelle s’arrête à la préparation. Ce message sert à lancer la production plus tard.
