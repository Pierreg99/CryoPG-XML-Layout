# ADR-001: Shared XML tree with platform adapters

Accepted for foundation; native runtime validation pending.

Options: A) shared Python XML inspection core and separate platform fixtures/adapters; B) single universal rendering engine; C) independent tools per platform. A minimizes duplicated parsing and avoids claiming semantic equivalence, at the cost of platform-specific adapter work. B risks lossy conversions; C duplicates security and validation effort.

Flow: input → bounded parser → generic tree → inspection or trusted validation/transformation. Browser studio uses its own DOMParser with non-executing schematic output; it does not share the Python runtime. Native rendering requires explicit adapters and separate toolchains. Future adapters must publish supported elements and unmapped properties.

DE: Gemeinsamer XML-Kern mit separaten Plattformadaptern. Keine verlustfreie Konvertierung versprochen. Der Browser nutzt einen eigenen Parser. Abnahme durch Fixtures, negative Sicherheitsfälle und native Builds pro Plattform.
