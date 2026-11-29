"""Validate an Evoria v1 fluid-profile exchange file outside Unity."""

import argparse
import json
import math
import sys
from pathlib import Path


RHEOLOGY_FIELDS = {
    "newtonian": ("viscosity_pa_s",),
    "power-law": ("consistency_pa_s_n", "flow_index"),
    "bingham": ("plastic_viscosity_pa_s", "yield_stress_pa"),
    "herschel-bulkley": ("consistency_pa_s_n", "flow_index", "yield_stress_pa"),
}


def require_object(value, path):
    if not isinstance(value, dict):
        raise ValueError(f"{path} doit être un objet JSON.")
    return value


def require_text(value, path):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{path} doit être un texte non vide.")
    return value


def require_number(value, path, *, positive=False):
    if type(value) not in (int, float):
        raise ValueError(f"{path} doit être un nombre.")
    if not math.isfinite(value) or value < 0 or (positive and value == 0):
        bound = "strictement positif" if positive else "positif ou nul"
        raise ValueError(f"{path} doit être fini et {bound}.")
    return value


def validate_rheology(mechanical):
    path = "mechanical.rheology"
    rheology = require_object(mechanical.get("rheology"), path)
    model = require_text(rheology.get("model"), f"{path}.model")
    if model not in RHEOLOGY_FIELDS:
        raise ValueError(f"{path}.model est inconnu pour le format v1.")
    for field in RHEOLOGY_FIELDS[model]:
        require_number(
            rheology.get(field), f"{path}.{field}", positive=field != "yield_stress_pa"
        )
    extras = set(rheology) - {"model", *RHEOLOGY_FIELDS[model]}
    if extras:
        raise ValueError(f"{path} contient les champs inattendus {', '.join(sorted(extras))}.")


def validate_phase(thermal):
    fields = ("solidus_k", "liquidus_k", "latent_heat_fusion_j_kg")
    if not any(field in thermal for field in fields):
        return
    solidus, liquidus, _ = (
        require_number(thermal.get(field), f"thermal.{field}", positive=True)
        for field in fields
    )
    if solidus > liquidus:
        raise ValueError("thermal.solidus_k doit être inférieur ou égal à liquidus_k.")


def validate_optics(optical):
    require_number(optical.get("ior"), "optical.ior", positive=True)
    roughness = require_number(optical.get("roughness"), "optical.roughness")
    if roughness > 1:
        raise ValueError("optical.roughness doit être comprise entre 0 et 1.")
    for field in ("absorption_m_inv_rgb", "scattering_m_inv_rgb"):
        channels = optical.get(field)
        if not isinstance(channels, list) or len(channels) != 3:
            raise ValueError(f"optical.{field} doit contenir trois coefficients RGB.")
        for index, channel in enumerate(channels):
            require_number(channel, f"optical.{field}[{index}]")


def validate_profile(data):
    profile = require_object(data, "profil")
    version = profile.get("schema_version")
    if type(version) is not int or version != 1:
        raise ValueError("schema_version doit être l’entier 1.")
    identifier = require_text(profile.get("id"), "id")
    require_text(profile.get("family"), "family")

    mechanical = require_object(profile.get("mechanical"), "mechanical")
    require_number(mechanical.get("density_kg_m3"), "mechanical.density_kg_m3", positive=True)
    require_number(mechanical.get("compressibility_pa_inv"), "mechanical.compressibility_pa_inv")
    if "surface_tension_n_m" in mechanical or "interface_with" in mechanical:
        require_number(mechanical.get("surface_tension_n_m"), "mechanical.surface_tension_n_m")
        require_text(mechanical.get("interface_with"), "mechanical.interface_with")
    validate_rheology(mechanical)

    thermal = require_object(profile.get("thermal"), "thermal")
    for field in ("reference_temperature_k", "initial_temperature_k", "specific_heat_j_kg_k"):
        require_number(thermal.get(field), f"thermal.{field}", positive=True)
    require_number(thermal.get("conductivity_w_m_k"), "thermal.conductivity_w_m_k")
    validate_phase(thermal)

    validate_optics(require_object(profile.get("optical"), "optical"))

    if "environment" in profile:
        environment = require_object(profile["environment"], "environment")
        for field in ("infiltration_m_s", "retention_kg_m2", "drying_time_s"):
            require_number(environment.get(field), f"environment.{field}")

    return identifier


def reject_constant(value):
    raise ValueError(f"La constante JSON {value} doit être finie.")


def main():
    parser = argparse.ArgumentParser(description="Valider le profil de fluide JSON v1.")
    parser.add_argument("profile", type=Path, help="chemin du profil JSON")
    args = parser.parse_args()
    try:
        with args.profile.open(encoding="utf-8-sig") as source:
            profile = json.load(source, parse_constant=reject_constant)
        identifier = validate_profile(profile)
    except (OSError, ValueError, OverflowError) as error:
        print(f"Profil invalide — {error}", file=sys.stderr)
        return 1

    print(f"Profil v1 valide — {identifier}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
