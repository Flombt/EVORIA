using System;
using System.Linq;
using Evoria.Exploration;
using UnityEditor;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace Evoria.Environment.Editor
{
    internal static class FirstValleyLocomotionSetup
    {
        private const string UndoLabel = "Set up First Valley locomotion";
        private const string Audio = "Assets/_Project/Audio/";
        private const string Effects = Audio + "Pack_Complet_Sons_Jeu_Libre_De_Droits/";
        private const string Breath = Audio + "Pack_Sons_Respiration_Personnage_CC0/";
        private const string Steps = Effects + "01_Pas_et_Deplacements/";
        private const string Water = Effects + "02_Eau_et_Nage/";
        private const string Calm = Breath + "01_Respiration_Calme_Repos/";
        private const string Effort = Breath + "02_Course_Effort_Essoufflement/";
        private const string Apnea = Breath + "03_Apnee_Eau_Noyade/";

        internal static bool Bind(Scene scene, ExplorationCamera rig, GameObject valley, MeshCollider terrain)
        {
            bool changed = false;
            if (!rig.HasLocomotion)
            {
                var sounds = LoadSounds();
                var audio = FirstValleySetup.GetOrAddComponent<LocomotionAudio>(rig.gameObject);
                var motion = FirstValleySetup.GetOrAddComponent<ImmersiveLocomotion>(rig.gameObject);
                var ambience = scene.GetRootGameObjects()
                    .Where(root => root.name == "First Valley ambience" || root.name == "First Valley environment cycle")
                    .SelectMany(root => root.GetComponentsInChildren<AudioSource>(true)).ToArray();

                Undo.RecordObjects(new UnityEngine.Object[] { rig, motion, audio }, UndoLabel);
                audio.Bind(sounds, ambience);
                motion.Bind(terrain, valley.GetComponentsInChildren<FirstValleyWaterMotion>(true));
                rig.BindLocomotion(motion);
                changed = true;
            }

            foreach (var collider in valley.GetComponentsInChildren<Collider>(true))
            {
                string name = FirstValleySetup.OriginalAssetName(collider.name);
                switch (name)
                {
                    case "GraniteBoulder":
                    case "ShaleOutcrop":
                    case "MossyBoulder":
                        changed |= Mark(collider, FootstepMaterial.Stone);
                        break;
                    case "FallenLog":
                    case "WeatheredStump":
                        changed |= Mark(collider, FootstepMaterial.Wood);
                        break;
                }
            }

            var supplied = scene.GetRootGameObjects().FirstOrDefault(root => root.name == ValleyAssetPack.RootName);
            if (supplied != null)
            {
                foreach (Transform model in supplied.transform)
                {
                    var source = PrefabUtility.GetCorrespondingObjectFromSource(model.gameObject);
                    if (source == null || source.name.Length < 2 || !int.TryParse(source.name.Substring(0, 2), out int id))
                        continue;

                    var material = id is 20 or 21 or 23 or 60 ? FootstepMaterial.Wood : FootstepMaterial.Stone;
                    foreach (var collider in model.GetComponentsInChildren<Collider>(true))
                        changed |= Mark(collider, material);
                }
            }
            return changed;
        }

        private static bool Mark(Collider collider, FootstepMaterial material)
        {
            if (collider.GetComponent<FootstepSurface>() != null)
                return false;

            var surface = Undo.AddComponent<FootstepSurface>(collider.gameObject);
            surface.Bind(material);
            if (PrefabUtility.IsPartOfPrefabInstance(surface))
                PrefabUtility.RecordPrefabInstancePropertyModifications(surface);
            return true;
        }

        private static LocomotionAudio.Clips LoadSounds() => new LocomotionAudio.Clips
        {
            Grass = Variants(Steps + "pas_herbe", 3),
            Wood = Variants(Steps + "pas_bois", 3),
            Stone = Variants(Steps + "pas_pierre", 3),
            Gravel = Variants(Steps + "pas_gravier", 3),
            Water = Variants(Steps + "pas_eau", 3),
            RunningBreaths = Variants(Effort + "respi_haletement_court", 4),
            JumpBreaths = Variants(Effort + "respi_souffle_effort_saut", 2),
            SurfaceBreaths = Variants(Apnea + "respi_sortie_eau_reprise_air", 2),
            Jump = Clip(Steps + "action_saut_impulsion"),
            LandSoft = Clip(Steps + "action_atterrissage_herbe"),
            LandHard = Clip(Steps + "action_atterrissage_pierre"),
            LandHeavy = Clip(Steps + "action_atterrissage_lourd"),
            SwimStroke = Clip(Water + "eau_eclaboussure_rapide"),
            Bubbles = Clip(Water + "eau_bulles_oxygene"),
            Emerge = Clip(Water + "eau_sortir"),
            CalmBreathing = Clip(Calm + "respi_calme_boucle"),
            Recovery = Clip(Effort + "respi_reprise_souffle_recuperation"),
            DiveBreath = Clip(Apnea + "respi_inspiration_avant_plongee"),
            Underwater = Clip(Water + "eau_sous_eau_boucle")
        };

        private static AudioClip[] Variants(string stem, int count) =>
            Enumerable.Range(1, count).Select(index => Clip($"{stem}_{index:00}")).ToArray();

        private static AudioClip Clip(string path)
        {
            var clip = AssetDatabase.LoadAssetAtPath<AudioClip>(path + ".wav");
            if (clip == null)
                throw new InvalidOperationException($"Missing locomotion sound {path}.wav. Run git lfs pull before importing.");
            return clip;
        }
    }
}
