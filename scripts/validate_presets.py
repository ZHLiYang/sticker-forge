#!/usr/bin/env python3
"""Validate presets.json against the Sticker Forge spec rules.

Checks: required fields, unique kebab-case ids, known character types /
expression sets / text languages, non-empty palette, consistency anchor
fields present, and `tested` honesty (entries must carry model + seed;
an empty list is the honest default, never fabricate entries).
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_prompt import EXPRESSION_SETS, PRESETS, load_presets  # noqa: E402

REQUIRED = ["id", "name_en", "name_zh", "character_type", "species_or_role",
            "appearance", "appearance_zh", "art_style", "palette",
            "line_style", "expression_set", "text_language", "bubble_style",
            "outline", "background", "personality", "tested"]
TYPES = {"animal", "person", "food", "object"}
LANGS = {"zh", "en", "bilingual"}
ID_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def validate(presets):
    errors = []
    seen = set()
    for p in presets:
        pid = p.get("id", "<missing id>")
        for field in REQUIRED:
            if field not in p:
                errors.append(f"{pid}: missing field '{field}'")
        if pid in seen:
            errors.append(f"{pid}: duplicate id")
        seen.add(pid)
        if not ID_RE.match(str(pid)):
            errors.append(f"{pid}: id is not kebab-case")
        if p.get("character_type") not in TYPES:
            errors.append(f"{pid}: unknown character_type '{p.get('character_type')}'")
        if p.get("expression_set") not in EXPRESSION_SETS:
            errors.append(f"{pid}: unknown expression_set '{p.get('expression_set')}'")
        if p.get("text_language") not in LANGS:
            errors.append(f"{pid}: unknown text_language '{p.get('text_language')}'")
        if not isinstance(p.get("palette"), list) or not p.get("palette"):
            errors.append(f"{pid}: palette must be a non-empty list")
        for field in ("appearance", "art_style", "line_style", "outline", "background"):
            if not str(p.get(field, "")).strip():
                errors.append(f"{pid}: '{field}' must be non-empty (consistency anchor)")
        tested = p.get("tested")
        if not isinstance(tested, list):
            errors.append(f"{pid}: tested must be a list")
        else:
            for entry in tested:
                if not isinstance(entry, dict) or "model" not in entry or "seed" not in entry:
                    errors.append(f"{pid}: tested entry must carry model + seed (no fabrication)")
    return errors


def main():
    presets = load_presets()
    errors = validate(presets)
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        print(f"{len(errors)} error(s) in {PRESETS}", file=sys.stderr)
        return 1
    print(f"{len(presets)} preset(s) valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
