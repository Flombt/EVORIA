# Entrées, regard et transitions de focus

## Choisir le contrat de lecture

Le projet verrouille Unity Input System `1.19.0`. `ExplorationCamera` lit actuellement `Keyboard.current` et `Mouse.current`. Les noms de touches physiques suivent la disposition américaine du périphérique. Les positions `W/A/S/D` donnent `Z/Q/S/D` sur un clavier français courant, tandis que l’interface peut récupérer le nom affiché sur la disposition réelle. Le contrôleur dispose de tests avec clavier et souris virtuels. Un remappage et la manette exigent une évolution explicite. [Clavier Input System 1.19](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.19/manual/Keyboard.html) · [Architecture existante](../../../../docs/ARCHITECTURE.md)

Pour une évolution, crée des actions de déplacement, regard souris, regard manette, course, posture et changement de mode. Garde séparés les groupes Exploration, Interface et Inspection. Un basculement ferme le groupe précédent, règle le curseur, vide les impulsions latentes et active le nouveau groupe. Pour un clic de capture, définis si le delta de ce même échantillon est accepté et vérifie que le bord n’introduit aucun saut.

| Entrée | Grandeur | Calcul |
|---|---|---|
| Souris | Delta accumulé depuis la mise à jour Input System, en unités de déplacement d’écran | `Δangle = delta × sensibilité_en_degrés_par_unité`. Multiplie par le signe d’inversion par axe. |
| Stick droit | Déflection analogique normalisée | `Δangle = courbe(stick) × vitesse_max_deg_s × Δt`. Conserve réponse diagonale et zones mortes cohérentes. |
| Clavier ou stick gauche | Direction ou commande d’amplitude | Limite la norme à 1 pour le clavier et conserve les petites amplitudes analogiques. Le moteur convertit en vitesse puis déplacement. |

Le delta du pointeur est remise à zéro par la mise à jour Input System et accumule les événements reçus dans cette mise à jour. Lis la valeur agrégée une fois dans la cadence choisie. Si tu traites chaque événement, récupère les incréments effectifs. Plusieurs callbacks d’action peuvent exposer une valeur déjà cumulée. Répartis les commandes entre horloges sans multiplier un delta par le nombre de ticks de simulation. [Souris Input System 1.19](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.19/manual/Mouse.html) · [Pointeur Input System 1.19](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.19/api/UnityEngine.InputSystem.Pointer.html)

Pour les sticks, règle une zone morte radiale intérieure, une saturation externe et une courbe de réponse progressive. Interroge les processors du contrôle et de l’action pour éviter une double zone morte. Expose sensibilités X/Y et inversions séparées par périphérique. Vérifie le signe du tangage selon le repère du rig. La Fondation applique le signe opposé au delta Y avant le bornage ±80°.

## Remappage, pause et reprise

- Utilise les groupes Keyboard & Mouse et Gamepad. Pour un binding composite, cible chaque partie et configure annulation et exclusion des commandes en conflit. Prépare une restauration des réglages. Libère toute opération de rebinding terminée, annulée ou devenue invalide. Sauvegarde les overrides avec `SaveBindingOverridesAsJson` et recharge la configuration compatible. [Bindings et rebinding Input System 1.19](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.19/manual/ActionBindings.html)
- Garde la capture utilisateur au clic en mode exploration. Échap, perte de focus et désactivation rendent le curseur. Au retour de focus, réarme le clic et laisse l’interface navigable. Suspend le regard et vide appuis et deltas antérieurs. Vérifie dans le vrai Player, car le mode batch et la fenêtre de l’éditeur ont une capture différente.
- Pour le test temporel, envoie la même somme de deltas souris et mesure l’angle final à 30, 60, 120 et 240 Hz disponibles. Tiens le même stick une seconde et compare la vitesse de rotation. Ajoute déconnexion/reconnexion, changement de layout, pause, perte de focus pendant une touche et reprise.

[Contrôleur](first-person-controller.md) · [Réglages d’accessibilité](camera-accessibility.md) · [Tests](validation-benchmarks.md)
