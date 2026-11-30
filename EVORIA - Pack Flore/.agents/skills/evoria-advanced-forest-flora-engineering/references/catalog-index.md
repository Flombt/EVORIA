# Catalogue de la flore forestière d’EVORIA

La [donnée d’index](catalog-index.json) conserve une entrée par ligne, avec clé stable, nom source, alias documentés, état, priorité et chemin. Une tâche par taxon commence par la recherche ciblée. Charger la fiche retournée puis le guide de construction selon le livrable. Pour une communauté, chercher par habitat dans les fiches du groupe ou partir des [huit zones](placement.md#la-vallée-de-la-source). Le [catalogue d’origine](source-catalog.md) conserve les descriptions, listes et réserves fournies.

```powershell
$catalogue = ".agents/skills/evoria-advanced-forest-flora-engineering/scripts/flora_catalog.py"
python $catalogue find "fougère mâle"
python $catalogue find "Rhytidiadelphus triquetrus"
python $catalogue list --category 08
python $catalogue list --priority
python $catalogue validate
```

Un taxon peut être trouvé par nom complet, alias, nom français ou identifiant. Ouvrir la fiche avec le chemin indiqué. Plusieurs résultats appellent le choix du taxon selon le rang et la demande.

| N° | Catégorie du catalogue | Entrées | Fiches |
|---|---|---:|---|
| 01 | Fougères et prêles | 14 | [ferns-horsetails](species/01-ferns-horsetails/) |
| 02 | Fleurs et herbacées de sous-bois | 22 | [forest-herbs](species/02-forest-herbs/) |
| 03 | Herbes, graminées et laîches forestières | 12 | [grasses-sedges](species/03-grasses-sedges/) |
| 04 | Arbustes et petits ligneux | 16 | [shrubs](species/04-shrubs/) |
| 05 | Plantes grimpantes et rampantes | 8 | [climbers-creepers](species/05-climbers-creepers/) |
| 06 | Fleurs de clairières et lisières | 16 | [meadow-edge-flowers](species/06-meadow-edge-flowers/) |
| 07 | Berges, sources et zones humides | 22 | [riparian-wetlands](species/07-riparian-wetlands/) |
| 08 | Plantes aquatiques flottantes et immergées | 10 | [aquatic-plants](species/08-aquatic-plants/) |
| 09 | Rochers, sommet et sols peu profonds | 10 | [rock-summit-plants](species/09-rock-summit-plants/) |
| 10 | Mousses et hépatiques | 12 | [bryophytes-liverworts](species/10-bryophytes-liverworts/) |
| 11 | Compléments du microécosystème (non végétaux) | 10 | [fungi-lichens](species/11-fungi-lichens/) |

## Première série

La liste suit l’ordre déclaré en annexe, avec la ronce conservée au rang d’agrégat dans l’attente d’une détermination. Les groupes constituent des dossiers de recherche, les associations locales suivent le profil écologique.

1. [Fougère mâle](./species/01-ferns-horsetails/flora-dryopteris-filix-mas.md)
2. [Fougère femelle](./species/01-ferns-horsetails/flora-athyrium-filix-femina.md)
3. [Fougère aigle](./species/01-ferns-horsetails/flora-pteridium-aquilinum.md)
4. [Scolopendre](./species/01-ferns-horsetails/flora-asplenium-scolopendrium.md)
5. [Polypode commun](./species/01-ferns-horsetails/flora-polypodium-vulgare.md)
6. [Oxalide petite-oseille](./species/02-forest-herbs/flora-oxalis-acetosella.md)
7. [Anémone sylvie](./species/02-forest-herbs/flora-anemone-nemorosa.md)
8. [Gaillet odorant](./species/02-forest-herbs/flora-galium-odoratum.md)
9. [Fraisier des bois](./species/02-forest-herbs/flora-fragaria-vesca.md)
10. [Violette des bois](./species/02-forest-herbs/flora-viola-reichenbachiana.md)
11. [Mélique uniflore](./species/03-grasses-sedges/flora-melica-uniflora.md)
12. [Pâturin des bois](./species/03-grasses-sedges/flora-poa-nemoralis.md)
13. [Canche cespiteuse](./species/03-grasses-sedges/flora-deschampsia-cespitosa.md)
14. [Laîche des bois](./species/03-grasses-sedges/flora-carex-sylvatica.md)
15. [Laîche espacée](./species/03-grasses-sedges/flora-carex-remota.md)
16. [Noisetier commun](./species/04-shrubs/flora-corylus-avellana.md)
17. [Houx commun](./species/04-shrubs/flora-ilex-aquifolium.md)
18. [Ronce commune (complexe)](./species/04-shrubs/flora-rubus-fruticosus-agg.md)
19. [Lierre grimpant](./species/05-climbers-creepers/flora-hedera-helix.md)
20. [Digitale pourpre](./species/06-meadow-edge-flowers/flora-digitalis-purpurea.md)
21. [Jonc épars](./species/07-riparian-wetlands/flora-juncus-effusus.md)
22. [Iris des marais](./species/07-riparian-wetlands/flora-iris-pseudacorus.md)
23. [Menthe aquatique](./species/07-riparian-wetlands/flora-mentha-aquatica.md)
24. [Hypne cyprès](./species/10-bryophytes-liverworts/flora-hypnum-cupressiforme.md)
25. [Thuidie à feuilles de tamaris](./species/10-bryophytes-liverworts/flora-thuidium-tamariscinum.md)
