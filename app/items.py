"""Practice items (SPEC 4.5): lookup and calc generators.

Generators are Python files defining ``generate(rng)`` that return
``{"prompt_vars": {...}, "answer": ...}``. Prompts and answers use ``{{name}}``
placeholders (double braces, so LaTeX braces are left alone); ``{{answer}}`` in the
answer text is replaced by the generated answer.
"""

from __future__ import annotations

import importlib.util
import random
import re
from dataclasses import dataclass
from pathlib import Path

from app.content.loader import ContentSet, Library
from app.content.models import Item

PLACEHOLDER_RE = re.compile(r"\{\{\s*([A-Za-z_][A-Za-z0-9_]*)\s*\}\}")


@dataclass
class ItemRef:
    cs: ContentSet
    item: Item

    @property
    def concept_id(self) -> str:
        return self.item.concept


def all_items(lib: Library) -> dict[str, ItemRef]:
    out: dict[str, ItemRef] = {}
    for cs in lib.sets.values():
        for items in cs.items.values():
            for it in items:
                out[it.id] = ItemRef(cs, it)
    return out


def fill(text: str, values: dict) -> str:
    def repl(m: re.Match) -> str:
        key = m.group(1)
        return str(values[key]) if key in values else m.group(0)

    return PLACEHOLDER_RE.sub(repl, text)


def placeholders(text: str) -> set[str]:
    return set(PLACEHOLDER_RE.findall(text))


_module_cache: dict[tuple[str, float], object] = {}


def _load_generator(path: Path):
    key = (str(path), path.stat().st_mtime)
    if key not in _module_cache:
        spec = importlib.util.spec_from_file_location(f"generator_{abs(hash(key))}", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)  # type: ignore[union-attr]
        _module_cache[key] = module
    return _module_cache[key]


@dataclass
class Rendered:
    prompt: str
    answer: str
    seed: int | None = None
    error: str | None = None


def render_item(ref: ItemRef, seed: int | None = None) -> Rendered:
    """Prompt and answer text for one attempt; runs the generator if the item has one."""
    item = ref.item
    if not item.generator:
        return Rendered(item.prompt, item.answer)
    if seed is None:
        seed = random.SystemRandom().randrange(1, 2**31)
    path = ref.cs.base / item.generator
    try:
        out = _load_generator(path).generate(random.Random(seed))
        values = dict(out["prompt_vars"])
        values["answer"] = out["answer"]
    except Exception as e:  # never crash on bad content
        return Rendered(item.prompt, item.answer, seed, f"generator {item.generator} failed: {e}")
    return Rendered(fill(item.prompt, values), fill(item.answer, values), seed)
