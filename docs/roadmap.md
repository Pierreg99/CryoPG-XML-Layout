# 100-phase roadmap / 100-Phasen-Plan

Priority is sequential within each dependency stage. Foundation items are **IMPLEMENTED**, meaning code or documentation exists, not that tests have passed. **OPEN** means future work. Stage gates: core tests → native builds and browser checks → dependency audit → reviewed release. Work in bounded batches; never merge automatically.

## Foundation

| Phase | Deliverable | Status |
|---|---|---|
| 001 | Pin repository revision | IMPLEMENTED |
| 002 | Create feature branch | IMPLEMENTED |
| 003 | Define architecture ADR | IMPLEMENTED |
| 004 | Document platform boundaries | IMPLEMENTED |
| 005 | Create package metadata | IMPLEMENTED |
| 006 | Create directory conventions | IMPLEMENTED |
| 007 | Create SVG identity | IMPLEMENTED |
| 008 | Create README navigation | IMPLEMENTED |
| 009 | Document local setup | IMPLEMENTED |
| 010 | Define rollback rules | IMPLEMENTED |

## Core

| Phase | Deliverable | Status |
|---|---|---|
| 011 | Bound input bytes | IMPLEMENTED |
| 012 | Reject DTD | IMPLEMENTED |
| 013 | Disable network parsing | IMPLEMENTED |
| 014 | Disable entity resolution | IMPLEMENTED |
| 015 | Bound tree depth | IMPLEMENTED |
| 016 | Bound node count | IMPLEMENTED |
| 017 | Inspect namespaced attributes | IMPLEMENTED |
| 018 | Expose Python SDK | IMPLEMENTED |
| 019 | Implement XPath query CLI | IMPLEMENTED |
| 020 | Implement SAX streaming interface | IMPLEMENTED |

## Validation

| Phase | Deliverable | Status |
|---|---|---|
| 021 | Implement standalone XSD validation | IMPLEMENTED |
| 022 | Reject external XSD composition | IMPLEMENTED |
| 023 | Add positive schema fixture | IMPLEMENTED |
| 024 | Add invalid schema test | IMPLEMENTED |
| 025 | Implement trusted XSLT 1.0 | IMPLEMENTED |
| 026 | Deny XSLT external access | IMPLEMENTED |
| 027 | Reject stylesheet imports | IMPLEMENTED |
| 028 | Add Relax NG support | IMPLEMENTED |
| 029 | Add Schematron support | IMPLEMENTED |
| 030 | Add XQuery adapter | IMPLEMENTED |

## Android

| Phase | Deliverable | Status |
|---|---|---|
| 031 | Add Android layout fixture | IMPLEMENTED |
| 032 | Classify Android namespace | IMPLEMENTED |
| 033 | Implement resource resolution | IMPLEMENTED |
| 034 | Add ConstraintLayout fixture | IMPLEMENTED |
| 035 | Add Material layout fixture | IMPLEMENTED |
| 036 | Add theme resources | IMPLEMENTED |
| 037 | Create Gradle app | IMPLEMENTED |
| 038 | Add emulator test | IMPLEMENTED |
| 039 | Add accessibility checks | IMPLEMENTED |
| 040 | Verify Android native build | VERIFIED (f365ce0; debug and lint) |

## Desktop

| Phase | Deliverable | Status |
|---|---|---|
| 041 | Add XAML example | IMPLEMENTED |
| 042 | Classify XAML namespace | IMPLEMENTED |
| 043 | Add FXML example | IMPLEMENTED |
| 044 | Classify FXML namespace | IMPLEMENTED |
| 045 | Add Qt UI example | IMPLEMENTED |
| 046 | Classify Qt UI root | IMPLEMENTED |
| 047 | Build WPF sample | IMPLEMENTED |
| 048 | Build JavaFX sample | IMPLEMENTED |
| 049 | Build Qt sample | IMPLEMENTED |
| 050 | Verify desktop native builds | VERIFIED (5006478) |

## Web and design

| Phase | Deliverable | Status |
|---|---|---|
| 051 | Add SVG fixture | IMPLEMENTED |
| 052 | Classify SVG namespace | IMPLEMENTED |
| 053 | Add XHTML fixture | IMPLEMENTED |
| 054 | Classify XHTML namespace | IMPLEMENTED |
| 055 | Create responsive studio theme | IMPLEMENTED |
| 056 | Create reusable CTA asset | IMPLEMENTED |
| 057 | Add design token schema | IMPLEMENTED |
| 058 | Add SVG sanitization module | IMPLEMENTED |
| 059 | Add layout conversion mappings | IMPLEMENTED |
| 060 | Verify accessibility | VERIFIED (f365ce0; automated studio checks only) |

## Studio

| Phase | Deliverable | Status |
|---|---|---|
| 061 | Create local editor | IMPLEMENTED |
| 062 | Add schematic preview | IMPLEMENTED |
| 063 | Add structure inspector | IMPLEMENTED |
| 064 | Add live update | IMPLEMENTED |
| 065 | Add file import | IMPLEMENTED |
| 066 | Add validated export | IMPLEMENTED |
| 067 | Add input and display limits | IMPLEMENTED |
| 068 | Add drag and drop | IMPLEMENTED |
| 069 | Add device preview profiles | IMPLEMENTED |
| 070 | Add automated browser tests | IMPLEMENTED |

## SDK and AI

| Phase | Deliverable | Status |
|---|---|---|
| 071 | Implement inspect command | IMPLEMENTED |
| 072 | Implement validate command | IMPLEMENTED |
| 073 | Implement transform command | IMPLEMENTED |
| 074 | Return CLI failure codes | IMPLEMENTED |
| 075 | Define agent roles | IMPLEMENTED |
| 076 | Define bounded handoffs | IMPLEMENTED |
| 077 | Implement AI provider adapter | IMPLEMENTED |
| 078 | Add opt-in AI generation | IMPLEMENTED |
| 079 | Add mapping confidence reports | IMPLEMENTED |
| 080 | Add package release workflow | IMPLEMENTED |

## Education

| Phase | Deliverable | Status |
|---|---|---|
| 081 | Create bilingual index | IMPLEMENTED |
| 082 | Add DE fundamentals lab | IMPLEMENTED |
| 083 | Add EN fundamentals lab | IMPLEMENTED |
| 084 | Add namespace labs | IMPLEMENTED |
| 085 | Add XSD labs | IMPLEMENTED |
| 086 | Add XSLT labs | IMPLEMENTED |
| 087 | Add studio exercises | IMPLEMENTED |
| 088 | Add security exercises | IMPLEMENTED |
| 089 | Add advanced native course | IMPLEMENTED |
| 090 | Add assessment and solutions | IMPLEMENTED |

## Release

| Phase | Deliverable | Status |
|---|---|---|
| 091 | Add unit test suite | IMPLEMENTED |
| 092 | Add malformed XML test | IMPLEMENTED |
| 093 | Add XXE tests | IMPLEMENTED |
| 094 | Add structure limit tests | IMPLEMENTED |
| 095 | Add external resource tests | IMPLEMENTED |
| 096 | Configure CI matrix | IMPLEMENTED |
| 097 | Configure read-only workflow token | IMPLEMENTED |
| 098 | Run dependency audit | VERIFIED (5006478) |
| 099 | Verify CI and browser/native gates | VERIFIED (f365ce0; configured automatic gates) |
| 100 | Publish reviewed release | OPEN |

Inventory: 99/100 implemented or historically verified, 1 open release gate. Phase 20 is a bounded SAX interface (not unbounded streaming); 38 includes instrumentation test source, not a completed emulator run; 47–49 have verified native builds at f365ce0. Phase 039 remains implemented, not device-verified. Phase 060 does not establish full WCAG conformance. Phase 099 excludes skipped manual emulator tests and does not imply production readiness. Phase 77/78 covers a provider contract and offline opt-in baseline, not a connected AI model. See verification.md for commit-specific evidence and release-gate.md for final acceptance. Historical VERIFIED status does not imply the latest head passed; desktop runtime/accessibility remain separate manual checks.