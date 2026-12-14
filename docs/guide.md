# Engineering guide / Entwicklerleitfaden

## SDK

```python
from cryo_xml import inspect_layout, validate, transform
from pathlib import Path
xml = Path("examples/generic/layout.xml").read_bytes()
print(inspect_layout(xml))
validate(xml, Path("schemas/layout.xsd").read_bytes())
print(transform(xml, Path("transforms/layout-to-text.xsl").read_bytes()).decode())
```

The parser bounds bytes, node count and depth; it rejects DTDs. XSD and XSLT must be locally trusted; external composition is rejected. XSLT access control denies file and network operations, but does not guarantee bounded CPU/memory. Do not expose transformation as a public service without isolation and quotas.

Der Parser begrenzt Eingabegröße, Knoten und Tiefe und lehnt DTDs ab. XSD und XSLT müssen aus vertrauenswürdigen Quellen stammen. Für öffentlich angebotene Transformationen sind Prozessisolation und Ressourcenlimits erforderlich.

## Platform boundary / Plattformgrenze

The SDK classifies document formats and provides a generic tree, not a lossless universal UI compiler. Native runtime builds require their corresponding Android SDK, .NET/WPF, JavaFX and Qt toolchains.

Das SDK klassifiziert Formate und erstellt einen generischen Baum, jedoch keinen verlustfreien UI-Compiler. Native Builds benötigen die jeweilige Toolchain.

## Acceptance / Abnahme

Run unit tests, then open the studio on localhost; try malformed XML, DOCTYPE, script elements (must be shown as text, never executed), import/export and mobile layout. Browser testing and native runtime verification remain separate release gates.

## XQuery 3.1 (optional)
Install with `python -m pip install '.[xquery]'`. The SaxonC adapter accepts only reviewed query names, never arbitrary user-supplied query code. Example: `from cryo_xml.xquery import run_xquery; print(run_xquery(b"<Layout><Card/></Layout>", "component-count"))`. This is not a general XQuery sandbox. API reference: https://www.saxonica.com/saxon-c/doc12/python/xquery/processor.html
