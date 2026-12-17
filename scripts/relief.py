#!/usr/bin/env python3
"""Composer une page animée à partir de fichiers locaux, sans service externe."""

import argparse
import base64
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAXIMUM = 2400


def image(path):
    """Appliquer l'orientation puis réencoder sans conserver les métadonnées privées."""
    try:
        from PIL import Image, ImageCms, ImageOps
    except ImportError:
        raise ValueError(
            "Pillow est nécessaire pour la commande avec photos. "
            "Vous pouvez aussi ouvrir relief.html sans installation."
        ) from None
    with Image.open(path) as source:
        if getattr(source, "is_animated", False):
            raise ValueError("Choisir des images fixes.")
        if source.format not in {"JPEG", "PNG", "WEBP", "TIFF", "AVIF", "BMP"}:
            raise ValueError(
                "Choisir une photo JPEG, PNG, WebP, BMP, TIFF ou AVIF lisible."
            )
        transparent = "A" in source.getbands() or "transparency" in source.info
        photo = ImageOps.exif_transpose(source)
        profile = photo.info.get("icc_profile")
        if profile:
            try:
                photo = ImageCms.profileToProfile(
                    photo,
                    ImageCms.ImageCmsProfile(io.BytesIO(profile)),
                    ImageCms.createProfile("sRGB"),
                    outputMode="RGBA" if transparent else "RGB",
                )
            except (OSError, ValueError, ImageCms.PyCMSError):
                pass
        photo = photo.convert("RGBA" if transparent else "RGB")
        photo.thumbnail((MAXIMUM, MAXIMUM), Image.Resampling.LANCZOS)
        if transparent and photo.getchannel("A").getextrema()[1] < 1:
            raise ValueError("Une image est entièrement transparente.")
        photo.info.clear()
        data = io.BytesIO()
        if transparent or source.format == "PNG":
            photo.save(data, "PNG", compress_level=7)
            kind = "png"
        else:
            photo.save(data, "JPEG", quality=94, subsampling=0, optimize=True)
            kind = "jpeg"
        return (
            "data:image/"
            + kind
            + ";base64,"
            + base64.b64encode(data.getvalue()).decode("ascii")
        )


def safe(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace(
        "<", r"\u003c"
    )


def fill(template, key, value):
    marker = f'<script type="application/json" id="{key}">'
    start = template.index(marker) + len(marker)
    return (
        template[:start] + safe(value) + template[template.index("</script>", start) :]
    )


def modele(effet):
    return (ROOT / "assets" / (effet + ".html")).read_text(encoding="utf-8")


def atelier(config):
    page = (ROOT / "relief.html").read_text(encoding="utf-8")
    page = fill(page, "modeles", {e: modele(e) for e in ("colonnes", "particules")})
    return fill(page, "options", config)


def color(s):
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", s):
        raise argparse.ArgumentTypeError("Indiquer six chiffres hexadécimaux après #.")
    return s


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "photos", nargs="*", type=Path, help="Fichiers locaux dans l'ordre souhaité"
    )
    parser.add_argument(
        "--atelier", action="store_true", help="Préparer le sélecteur local sans photos"
    )
    parser.add_argument(
        "--sortie", required=True, type=Path, help="Nouveau fichier HTML"
    )
    parser.add_argument(
        "--effet", choices=["colonnes", "particules"], default="colonnes"
    )
    parser.add_argument("--colonnes", choices=[2, 3], type=int, default=3)
    parser.add_argument("--angle", choices=[0, 6], type=int, default=6)
    parser.add_argument("--mode", choices=["relief", "edition"], default="relief")
    parser.add_argument("--titre", default="")
    parser.add_argument("--surtitre", default="")
    parser.add_argument("--logo", type=Path)
    parser.add_argument("--fond", default="#00615e", type=color)
    parser.add_argument("--texte", default="#f2efe5", type=color)
    parser.add_argument("--vent", type=float, default=0.4, help="Valeur de 0 à 1")
    parser.add_argument("--negatif", action="store_true")
    opt = parser.parse_args()
    if not 0 <= opt.vent <= 1:
        parser.error("Le vent doit être compris entre 0 et 1.")
    if opt.sortie.suffix.lower() != ".html":
        parser.error("Choisir un fichier de sortie se terminant par .html.")
    if opt.atelier and (opt.photos or opt.logo):
        parser.error("Sélectionner les images après avoir ouvert la page locale.")
    if not opt.atelier and not opt.photos:
        parser.error("Indiquer des photos ou utiliser --atelier.")
    if opt.effet == "particules" and (len(opt.photos) > 2 or opt.logo):
        parser.error(
            "Les particules acceptent une ou deux images, sans logo supplémentaire."
        )
    cfg = {
        k: v
        for k, v in vars(opt).items()
        if k not in ("photos", "sortie", "atelier", "logo")
    }
    if opt.atelier:
        result = atelier(cfg)
    else:
        cfg["images"] = [image(p) for p in opt.photos]
        if opt.logo:
            cfg["logo"] = image(opt.logo)
        result = fill(modele(opt.effet), "donnees", cfg)
    with opt.sortie.open("x", encoding="utf-8") as out:
        out.write(result)
    print(f"Page créée dans {opt.sortie}")


if __name__ == "__main__":
    try:
        run()
    except FileExistsError:
        sys.exit("Ce fichier existe déjà. Choisir un autre nom.")
    except (OSError, ValueError) as err:
        sys.exit(f"Création impossible. {err}")
