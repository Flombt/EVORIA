using System;
using System.Collections.Generic;
using UnityEngine;

namespace Evoria.Exploration
{
    [DisallowMultipleComponent]
    public sealed class LocomotionAudio : MonoBehaviour
    {
        [Serializable]
        public sealed class Clips
        {
            public AudioClip[] Grass;
            public AudioClip[] Wood;
            public AudioClip[] Stone;
            public AudioClip[] Gravel;
            public AudioClip[] Water;
            public AudioClip[] RunningBreaths;
            public AudioClip[] JumpBreaths;
            public AudioClip[] SurfaceBreaths;
            public AudioClip Jump;
            public AudioClip LandSoft;
            public AudioClip LandHard;
            public AudioClip LandHeavy;
            public AudioClip SwimStroke;
            public AudioClip Bubbles;
            public AudioClip Emerge;
            public AudioClip CalmBreathing;
            public AudioClip Recovery;
            public AudioClip DiveBreath;
            public AudioClip Underwater;
        }

        [SerializeField] private Clips clips = new Clips();
        [SerializeField] private AudioSource[] worldSources = Array.Empty<AudioSource>();
        [SerializeField, Range(0f, 1f)] private float volume = .85f;

        private readonly List<AudioLowPassFilter> worldFilters = new List<AudioLowPassFilter>();
        private GameObject audioRoot;
        private AudioSource actions;
        private AudioSource breathing;
        private AudioSource calmLoop;
        private AudioSource submergedLoop;
        private AudioClip previousStep;
        private AudioClip previousBreath;
        private float underwaterBlend;
        private float filterAmount;

        internal float BreathingMotion
        {
            get
            {
                if (calmLoop == null || !calmLoop.isPlaying)
                    return 0f;

                float loopPhase = (float)calmLoop.timeSamples / calmLoop.clip.samples;
                return Mathf.Sin(4f * Mathf.PI * loopPhase) * (1f - underwaterBlend);
            }
        }

        private void Awake()
        {
            audioRoot = new GameObject("First person sound");
            audioRoot.transform.SetParent(transform, false);
            actions = CreateVoice("Contacts", null);
            breathing = CreateVoice("Breathing events", null);
            calmLoop = CreateVoice("Calm breath", clips.CalmBreathing);
            submergedLoop = CreateVoice("Water around the head", clips.Underwater);
            foreach (var source in worldSources)
            {
                if (source == null || source.GetComponent<AudioLowPassFilter>() != null)
                    continue;

                var filter = source.gameObject.AddComponent<AudioLowPassFilter>();
                filter.enabled = false;
                worldFilters.Add(filter);
            }
        }

        public void Bind(Clips sounds, AudioSource[] ambience)
        {
            clips = sounds;
            worldSources = ambience;
        }

        internal void Step(FootstepMaterial material, float running, int contact)
        {
            var samples = material switch
            {
                FootstepMaterial.Wood => clips.Wood,
                FootstepMaterial.Stone => clips.Stone,
                FootstepMaterial.Gravel => clips.Gravel,
                FootstepMaterial.Water => clips.Water,
                _ => clips.Grass
            };
            Play(actions, Choose(samples, ref previousStep), Mathf.Lerp(.34f, .58f, running), true);
            if (running > .55f && contact % 3 == 0)
                Play(breathing, Choose(clips.RunningBreaths, ref previousBreath), .37f, true);
        }

        internal void Jump()
        {
            Play(actions, clips.Jump, .37f, true);
            Play(breathing, Choose(clips.JumpBreaths, ref previousBreath), .37f, true);
        }

        internal void Land(FootstepMaterial material, float impact)
        {
            if (material == FootstepMaterial.Water)
            {
                Play(actions, Choose(clips.Water, ref previousStep), .46f + .19f * impact, true);
                return;
            }

            var clip = impact > .68f ? clips.LandHeavy : material == FootstepMaterial.Stone ?
                clips.LandHard : clips.LandSoft;
            Play(actions, clip, .32f + .25f * impact, true);
        }

        internal void Stroke(bool submerged, int contact)
        {
            if (!submerged)
                Play(actions, clips.SwimStroke, .38f, true);
            else if (contact % 4 == 0)
                Play(actions, clips.Bubbles, .12f, true);
        }

        internal void PrepareDive() => Play(breathing, clips.DiveBreath, .41f, false);

        internal void Recover() => Play(breathing, clips.Recovery, .31f, false);

        internal void CrossWaterline(bool submerged)
        {
            if (breathing != null)
                breathing.Stop();
            if (submerged)
                return;

            Play(actions, clips.Emerge, .28f, false);
            Play(breathing, Choose(clips.SurfaceBreaths, ref previousBreath), .56f, true);
        }

        internal void Mix(bool submerged, bool swimming, float effort, float dt)
        {
            if (!isActiveAndEnabled)
                return;

            underwaterBlend = Mathf.MoveTowards(underwaterBlend, submerged ? 1f : 0f, dt * 5f);
            float muffled = Mathf.SmoothStep(0f, 1f, underwaterBlend);
            SetLoop(submergedLoop, .38f * volume * muffled, dt);
            float restBreath = (swimming ? .036f : .07f) * (1f - effort);
            SetLoop(calmLoop, restBreath * volume * (1f - muffled), dt);
            SetWorldFilter(muffled);
        }

        internal void Silence()
        {
            underwaterBlend = 0f;
            SetWorldFilter(0f);
            if (actions != null)
                actions.Stop();
            if (breathing != null)
                breathing.Stop();
            StopLoop(calmLoop);
            StopLoop(submergedLoop);
        }

        private AudioSource CreateVoice(string voiceName, AudioClip clip)
        {
            var voice = new GameObject(voiceName);
            voice.transform.SetParent(audioRoot.transform, false);
            var source = voice.AddComponent<AudioSource>();
            source.clip = clip;
            source.loop = clip != null;
            source.playOnAwake = false;
            source.spatialBlend = 0f;
            source.volume = clip != null ? 0f : 1f;
            return source;
        }

        private void Play(AudioSource source, AudioClip clip, float gain, bool varyPitch)
        {
            if (!isActiveAndEnabled || source == null || clip == null)
                return;

            source.pitch = varyPitch ? UnityEngine.Random.Range(.965f, 1.035f) : 1f;
            source.PlayOneShot(clip, gain * volume);
        }

        private static AudioClip Choose(AudioClip[] samples, ref AudioClip last)
        {
            if (samples == null || samples.Length == 0)
                return null;

            int index = UnityEngine.Random.Range(0, samples.Length);
            if (samples.Length > 1 && samples[index] == last)
                index = (index + 1) % samples.Length;
            last = samples[index];
            return last;
        }

        private static void SetLoop(AudioSource source, float target, float dt)
        {
            if (source == null || source.clip == null)
                return;
            source.volume = Mathf.MoveTowards(source.volume, target, dt * 2.4f);
            if (target > .001f && !source.isPlaying)
                source.Play();
            else if (target <= .001f && source.volume <= .001f && source.isPlaying)
                source.Stop();
        }

        private static void StopLoop(AudioSource source)
        {
            if (source == null)
                return;

            source.Stop();
            source.volume = 0f;
        }

        private void SetWorldFilter(float amount)
        {
            if (Mathf.Approximately(filterAmount, amount))
                return;

            filterAmount = amount;
            foreach (var filter in worldFilters)
            {
                if (filter == null)
                    continue;
                filter.enabled = amount > .001f;
                filter.cutoffFrequency = 22000f * Mathf.Pow(680f / 22000f, amount);
            }
        }

        private void OnDisable() => Silence();

        private void OnDestroy()
        {
            foreach (var filter in worldFilters)
                if (filter != null)
                    Destroy(filter);
            if (audioRoot != null)
                Destroy(audioRoot);
        }
    }
}
