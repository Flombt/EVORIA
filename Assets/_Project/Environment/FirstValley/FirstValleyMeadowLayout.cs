using System;
using UnityEngine;

namespace Evoria.Environment
{
    [PreferBinarySerialization]
    public sealed class FirstValleyMeadowLayout : ScriptableObject
    {
        [Serializable]
        public struct Tile
        {
            public Bounds Bounds;
            public Matrix4x4[] Tufts;
        }

        [SerializeField] private Tile[] tiles = Array.Empty<Tile>();

        public Tile[] Tiles => tiles;

#if UNITY_EDITOR
        public void SetTiles(Tile[] value) => tiles = value;
#endif
    }
}
