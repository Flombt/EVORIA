"""Resolve the canonical destination of a finished EVORIA Blender asset."""

from argparse import ArgumentParser
from pathlib import Path


LIBRARY = "ASSETS_3D_READY"
CATEGORIES = (
    "Trees", "Plants", "Grass", "Water", "Rocks", "Ground", "Fungi",
    "Moss_Lichen", "Deadwood", "Natural_Details", "Wildlife", "Structures",
)
PROJECT_ROOT = Path(__file__).resolve().parents[2]


def ready_path(category: str, filename: str, *, bundle: bool = False) -> Path:
    """Return the absolute destination derived from this checkout."""
    if category not in CATEGORIES:
        raise ValueError(f"Catégorie Blender inconnue ({category!r})")
    name = Path(filename)
    if (
        any(character in filename for character in '/\\:\0')
        or name.suffix.casefold() != ".blend"
        or name.stem in ("", ".", "..")
    ):
        raise ValueError("Indiquer un nom de fichier .blend sans chemin.")
    folder = PROJECT_ROOT / LIBRARY / category
    if bundle:
        folder /= name.stem
    return folder / filename


def rebuild_output(category: str, work_root: Path, legacy_output: Path) -> Path:
    """Keep historical staging paths when reproducing a build outside the live checkout."""
    if work_root.resolve() != PROJECT_ROOT or not (PROJECT_ROOT / ".git").exists():
        return legacy_output
    output = ready_path(category, legacy_output.name)
    if output.exists():
        raise FileExistsError(f"Source prête déjà présente ({output}). Rejouer dans une copie de travail.")
    return output


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("category", choices=CATEGORIES)
    parser.add_argument("filename", metavar="FICHIER.blend")
    parser.add_argument("--bundle", action="store_true", help="Sous-dossier pour les dépendances nécessaires")
    args = parser.parse_args()
    try:
        path = ready_path(args.category, args.filename, bundle=args.bundle)
    except ValueError as error:
        parser.error(str(error))
    print(path.as_posix())


if __name__ == "__main__":
    main()
