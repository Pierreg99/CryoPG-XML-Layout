"""Explicit opt-in and dependency injection; no network provider by default."""
from typing import Protocol
from lxml import etree
from .core import parse, validate, MAX_BYTES


class LayoutProvider(Protocol):
    def generate(self, prompt: str) -> bytes: ...


class LocalTemplateProvider:
    """Deterministic offline baseline, not a trained AI model."""
    def generate(self, prompt):
        root = etree.Element("Layout", title="Generated layout")
        etree.SubElement(root, "Card", text=prompt)
        return etree.tostring(root)


def generate_layout(prompt, provider, trusted_schema, *, consent=False):
    if not consent:
        raise PermissionError("Generation requires explicit opt-in")
    if not isinstance(prompt, str) or not prompt.strip() or len(prompt) > 2000:
        raise ValueError("Prompt must contain 1–2000 characters")
    output = provider.generate(prompt)
    if not isinstance(output, bytes) or len(output) > MAX_BYTES:
        raise ValueError("Invalid provider output")
    parse(output)
    validate(output, trusted_schema)
    return output
