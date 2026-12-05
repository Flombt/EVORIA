# SOIL-028 — Terre fraîche légèrement humide

**État paramétrique · P0**

Appliquer le réglage de fraîcheur au profil déjà choisi et lire les entrées de surface existantes.

## Contexte et échelle

Terre légèrement humide en creux, sous couvert ou dans une zone rétentrice. Comparer un coupon au même sol dans un état plus exposé.

## Géométrie, matière et variante

- **Structure.** Conserver mottes et volumes stables en absence de changement physique. Remplir de fines uniquement les creux observés du profil.
- **PBR.** Moduler localement albédo et rugosité selon rétention, exposition et matière. Comparer une phase minérale et une phase organique.
- **Variante.** Utiliser une progression limitée du sec vers le frais, avec courbe ou état d’aperçu déclaré.

## Implantation et contrôle

Conserver les IDs et ancrages à support inchangé. Respecter l’unité et la validité indiquées par le fournisseur. À exposition fixe, la différence de fraîcheur reste nuancée et le relief se lit encore.

**Contrôle V2.** Les creux frais et faces davantage exposées conservent matière sèche ou humide par plages. Vérifier le relief en solide à deux niveaux de mouillage.

## Prompt individuel

> Sur le maître de terre choisi, règle une fraîcheur légère avec rétentions distinctes pour le fond et les clastes. Vérifie à éclairage d’aperçu constant la continuité d’implantation entre deux valeurs proches. Garde ce réglage dans le maître du profil compatible et livre la source éditable en MODEL_ONLY.

[États de surface](../moisture-and-surface-states.md) · [PBR métrique](../pbr-microrelief-and-scale.md) · [Contrat de pose](../vegetation-contact-and-transitions.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
