# Release candidate checklist / Freigabecheckliste

No publication or merge is performed by CI. Candidate packages are retained as workflow artifacts, with SHA-256 manifest and checkout commit SHA. A digest proves consistency, not author identity or code safety.

## Required gates (same reviewed revision)
- Core Python matrix and XQuery adapter green.
- Android debug APK, instrumentation APK and lint report produced; emulator interaction and accessibility checks pass on a supported emulator. If Maven Central returns HTTP 429 after bounded retry, record BLOCKED. Physical device verification is a separate manual gate.
- WPF, JavaFX and Qt builds green; Qt smoke test green; visual/assistive technology review on supported desktops recorded separately.
- Studio Chromium regression suite and automated axe scan green; keyboard-only and screen-reader review before claiming accessibility conformance.
- Runtime Python dependency audit and npm audit green; native dependency audit and manual security review before a production release.
- Wheel/sdist built, twine check, installed CLI smoke test and checksum manifest verified. Review licensing, signing and version metadata before publishing.
- Maintainer reviews PR, confirms no unresolved security issues and explicitly approves publication. Never publish from this checklist automatically.

## DE
Alle Nachweise müssen zur geprüften Revision passen. Ein grüner Build ist kein vollständiger Laufzeit-, Sicherheits- oder Barrierefreiheitsnachweis. Ein Debug-APK ist kein signiertes Produktionspaket. Ohne geprüfte Lizenz, Signierung, Freigabe und erfolgreiche Abnahme bleibt Phase 100 offen.

Rollback: discard candidate artifact or revert the feature commit in a reviewed PR. Do not force-push or overwrite main.
