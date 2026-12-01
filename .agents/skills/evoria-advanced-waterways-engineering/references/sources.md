# Sources techniques et références naturelles

Consultations et constats consignés le 1er décembre 2026. Pour une production, consigner le périmètre, la licence et l’usage de chaque photo, vidéo et document. Une valeur de banc d’essai est annotée comme illustrative. Le [catalogue source](source-catalog.md) fixe les identifiants, familles et priorités d’origine.

<a id="unity"></a>

## Unity HDRP et Agent Skills

- Capacités, restrictions de transparence, reflets, ombres, ray tracing et anticrénelage. [HDRP 17.2](https://docs.unity.cn/Packages/com.unity.render-pipelines.high-definition%4017.2/manual/water-capabilities-of-the-water-system.html) · [HDRP 17.6](https://docs.unity.cn/Packages/com.unity.render-pipelines.high-definition%4017.6/manual/water-capabilities-of-the-water-system.html)
- Courant et cartes versionnées, expérience à répéter sur la surface et les requêtes. [Current maps 17.2](https://docs.unity.cn/Packages/com.unity.render-pipelines.high-definition%4017.2/manual/water-create-a-current-in-the-water-system.html) · [WaterSurface 17.2](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/api/UnityEngine.Rendering.HighDefinition.WaterSurface.html)
- Point d’entrée et Water Samples. [Water 17.1, référence historique](https://docs.unity.cn/Packages/com.unity.render-pipelines.high-definition%4017.1/manual/water.html) · [Samples HDRP 17.6](https://docs.unity.cn/Packages/com.unity.render-pipelines.high-definition%4017.6/manual/HDRP-Sample-Content.html)
- Alembic Unity 6.0 documente une version publiée pour cet éditeur. Une résolution séparée s’applique à l’éditeur et la plateforme du lot. [Unity 6.0 Alembic](https://docs.unity3d.com/cn/6000.0/Manual/com.unity.formats.alembic.html)
- Format, front matter et découverte progressive. [Agent Skills Specification](https://agentskills.io/specification) · [OpenAI, emplacement local des skills Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

<a id="blender"></a>

## Blender

- Domaines, stockage du cache, options FLIP/APIC et propriétés bpy. La présence des paramètres a aussi été vérifiée sur l’exécutable local 5.2.1. [Réglages du domaine Blender](https://docs.blender.org/manual/de/5.2/physics/fluid/type/domain/settings.html) · [Manuel du cache 5.2 LTS](https://docs.blender.org/manual/id/5.2/physics/fluid/type/domain/cache.html) · [FluidDomainSettings](https://docs.blender.org/api/5.2/bpy.types.FluidDomainSettings.html)
- États de simulation en Geometry Nodes et réglages de matière pour inspection en vue 3D. [Simulation Zone 5.2](https://docs.blender.org/manual/en/5.2/modeling/geometry_nodes/simulation/simulation_zone.html) · [Material Settings 5.2](https://docs.blender.org/manual/en/5.2/render/materials/settings.html)
- Lors d’une intégration distincte, vérifier l’échange d’animation dans la version locale. [Manuel Alembic Blender](https://docs.blender.org/manual/en/latest/files/import_export/alembic.html)

<a id="usgs"></a>
<a id="hec"></a>
<a id="cfl"></a>
<a id="weir"></a>

## Mesure et modélisation hydraulique

- Mesure du débit par sections et vitesse moyenne. [USGS, How Streamflow Is Measured](https://www.usgs.gov/water-science-school/science/how-streamflow-measured)
- Équations de quantité de mouvement, géométrie et Manning, choix de pas et grille. [USACE, HEC-RAS équations 1D](https://www.hec.usace.army.mil/confluence/rasdocs/ras1dtechref/6.4/theoretical-basis-for-one-dimensional-and-two-dimensional-hydrodynamic-calculations/1d-unsteady-flow-hydrodynamics/semi-implicit-finite-volume-scheme/hydraulic-equations-1d-fv) · [HEC-RAS, Grid Size and Time Step](https://www.hec.usace.army.mil/confluence/rasdocs/r2dum/6.2/running-a-model-with-2d-flow-areas/selecting-an-appropriate-grid-size-and-time-step)
- Relation de décharge, géométrie et charge de seuil. [USACE, HEC-HMS Spillways](https://www.hec.usace.army.mil/confluence/hmsdocs/hmstrm/reservoir-modeling/reservoir-modeling-concepts-and-equations/spillways)

<a id="brgm"></a>
<a id="noaa"></a>
<a id="shom"></a>
<a id="waves"></a>

## Milieux, météo côtière et houle

- Infiltration, ruissellement, temps de réponse et vidange vers les sources et milieux humides. [BRGM, eaux souterraines](https://www.brgm.fr/fr/actualite/dossier-thematique/eau-souterraine-secheresse-inondations-faq-questions-frequentes)
- Constituants locaux, somme harmonique et datum. [NOAA Tides & Currents](https://tidesandcurrents.noaa.gov/about_harmonic_constituents)
- Surcote, hauteur observée et prédiction astronomique. [SHOM REFMAR](https://refmar.shom.fr/surcote-decote-niveaux-extremes)
- Transformation des vagues sur la zone littorale et déferlement. [USACE, Surf Zone Wave Transformation](https://erdc-library.erdc.dren.mil/bitstream/11681/12548/1/CERC-93-11.pdf)

<a id="iapws"></a>
<a id="pope"></a>
<a id="apic"></a>

## Propriétés et simulation

- Relations pour indice de réfraction (R9-97), tension (R1-76) et viscosité (R12-08) selon les conditions. [Publications IAPWS](https://iapws.org/documents/release) · [IAPWS, viscosité de l’eau](https://iapws.org/technical-guidance/release/viscosity)
- Mesure spectrale de l’absorption de l’eau pure, domaine visible. [Pope et Fry, Applied Optics](https://doi.org/10.1364/AO.36.008710)
- Comparer les méthodes sur le cas d’usage, avec observables et budgets retenus. [Jiang et al., APIC](https://doi.org/10.1145/2766996) · [Macklin et Müller, Position Based Fluids](https://blog.mmacklin.com/project/pbf/)

<a id="internal"></a>

## Catalogues et provenances EVORIA

- Géologie et flore conservent leurs propres observations, provenance et statut. [GEO](../../evoria-advanced-geology-ground-engineering/references/catalog-index.md) · [Flore](../../evoria-advanced-forest-flora-engineering/references/catalog-index.md)
- Pour une photo réelle vs une image générée, enregistrer l’auteur, la source, la date, les droits et l’objectif de référence. [Flux Reference Factory](assets-reference-factory.md)
