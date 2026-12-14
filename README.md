<p align="center"><img src="assets/banner.svg" alt="CryoPG XML Layout"></p>

<p align="center"><a href="docs/guide.md"><img src="assets/cta.svg" alt="Open engineering guide" width="240"></a></p>

[Studio](apps/studio/) · [CLI & SDK](docs/guide.md) · [Native apps](native/) · [Examples](examples/) · [Masterclass DE/EN](masterclass/) · [100 phases](docs/roadmap.md) · [Agents](agents/) · [CI](https://github.com/Pierreg99/CryoPG-XML-Layout/actions) · [Security](SECURITY.md)

## XML Engineering / XML-Entwicklung

A Python XML toolkit and browser-based schematic layout studio. / Ein Python-Toolkit für XML und ein browserbasiertes Studio zur schematischen Layout-Vorschau.

**Maturity / Reifegrad:** expanded engineering preview, native samples and verification gates. / Erweiterte Entwicklungsvorschau, native Beispiele und Abnahme-Gates.

## Quickstart / Schnellstart

```sh
python -m venv .venv
# Activate the virtual environment for your OS.
python -m pip install .
cryo-xml inspect examples/android/res/layout/activity_main.xml
cryo-xml validate examples/generic/layout.xml schemas/layout.xsd
cryo-xml transform examples/generic/layout.xml transforms/layout-to-text.xsl
python -m unittest discover -s tests -v
python -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000/apps/studio/ in your browser. The studio never executes imported XML or SVG; it displays element names and text as schematic components.

## Engineering areas / Entwicklungsbereiche

| Area | Foundation |
|---|---|
| XML Core | bounded parser, JSON structure |
| Android | layout example and classification |
| Desktop | XAML, FXML, Qt examples |
| Web | SVG and XHTML examples |
| Validation | standalone XSD |
| Transformation | trusted XSLT 1.0 |
| Design | responsive studio theme, SVG assets |
| Studio | editor, preview, inspector, import/export |
| AI | role contracts, no provider connection |
| SDK & CLI | Python API and three commands |
| Security | input limits, DTD rejection, external XSLT access denial |
| Masterclass | bilingual introductory labs |

## Advanced tools / Erweiterte Werkzeuge

```sh
cryo-xml-tools xpath examples/generic/layout.xml "count(/Layout/*)"
cryo-xml-tools rng examples/generic/layout.xml schemas/layout.rng
cryo-xml-tools sch examples/generic/layout.xml schemas/layout.sch
cryo-xml-tools map examples/android/res/layout/activity_main.xml
cryo-xml-tools generate-local "Hello" schemas/layout.xsd --consent
```

Four native app projects, browser palette and device profiles, SAX, XPath, Relax NG, Schematron, safe SVG subset, design tokens, mapping reports and explicit provider opt-in. The local template provider is not a trained model. An optional fixed-query SaxonC adapter is available; production publication and release verification remain open; see [evidence](docs/verification.md).

## Release gate / Freigabe
[Verification evidence](docs/verification.md) · [Release checklist](docs/release-gate.md). No automatic publication.
