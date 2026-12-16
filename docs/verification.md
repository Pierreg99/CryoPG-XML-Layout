# Verification / Verifikation

## Observed historical CI
Foundation commit 61919ab5626f7b05e59ee8a50dc26e891744c099: [PR run 49395121610](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49395121610) and [push run 49395094400](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49395094400) completed successfully, Python 3.10/3.12/3.13 all green. No foundation CI repair was required.
Standards commit e11ebb7297633e10926ebf9bbe202e6eb49692d0: [push run 49395552512](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49395552512) completed successfully.

## New gates
Native builds, browser tests, package build and audit are configured. Completion must be checked on the actual head revision; no result is inferred from configuration. Android instrumentation source exists; emulator execution, accessibility audit, full native UI runtime checks, XQuery runtime and reviewed public release are not confirmed. No external model or provider credentials configured. No automated publishing.

## Native build evidence and repair
Commit 13ab5cb826b7445007f4bccddbcb98829a4e5309: [Python CI 49395694654](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49395694654) passed on all three versions. [Native run 49395694713](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49395694713): WPF, JavaFX and Qt builds passed, including Qt offscreen smoke test. Android failed before compilation because sdkmanager was absent (exit 127, job 152031535828). Added Android SDK setup action; subsequent results must be checked. A manual emulator job is configured, not run. Optional fixed-query SaxonC adapter added with separate CI.

## Studio and audit repair
Commit dfdf29715747d26cdb591fb61cb537768967d65f: [core 49395921548](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49395921548) passed. [Browser 49395921807](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49395921807) failed before tests because Playwright 1.51.1 did not support Ubuntu 26.04; npm also reported two high severity findings. Pin Ubuntu 24.04 and Playwright 1.66.0; add npm audit gate. [Package 49395921829](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49395921829) built and installed the wheel successfully but strict audit failed because the unpublished project itself is not on PyPI. Audit now targets the exact resolved runtime dependencies in a dedicated environment, including optional SaxonC, excluding only the local unpublished project. No audit bypass or claimed clean result; new checks must pass.

## Second Android repair and XQuery evidence
Commit 86dc5745a970f83d7d32c9d4ab89951d5e4e23e3: [core 49396060929](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49396060929) and [XQuery 49396061171](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49396061171) passed. WPF, JavaFX and Qt passed again in [native 49396060914](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49396060914); Android setup v3 failed while requesting the obsolete SDK package tools (job 152032861489). Second repair: v4 with explicit packages, Ubuntu 24.04 and no blanket license acceptance. See upstream https://github.com/android-actions/setup-android. Any license provisioning failure must be handled by the maintainer, not bypassed. Emulator job skipped. New revision not yet verified.

## PR #2 initial final gate (head 5006478048770a17cefde7fd0731aa72b44aa63b)
[Core PR 49396417678](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49396417678), [XQuery 49396417725](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49396417725), and [package/audit 49396417787](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49396417787) passed. [Native 49396417771](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49396417771): WPF, JavaFX, Qt (including smoke) passed; Android SDK setup succeeded but dependency resolution returned HTTP 429 from Maven Central (job 152034124905); no APK or lint evidence. [Browser 49396417747](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49396417747): two tests passed (inert markup/DTD and import/export); native drag test failed (job 152034124318). Repairs: visible drop zone and dragover copy handling, actual mouse drag regression and rejected-payload regression, keyboard/reflow/axe scan; bounded Android retry on 429 only, static and instrumentation accessibility checks. Re-run on repaired revision required. No WCAG conformance or Android device verification claimed.

## Package audit detail
PR job 152034123705 (49396417787) built wheel and sdist, installed the wheel, ran the CLI, audited lxml==6.2.1 and saxonche==13.1.1 with result "No known vulnerabilities found", and uploaded artifact 16812840072. Scope is Python runtime packages only. Desktop build verification and dependency audit are historical passes, not claims about later revisions. Release checksum manifest and checklist added; publication remains blocked pending reviewed final gates.

## PR #3 final automated verification — 2026-12-15
Source head f365ce02e6c3956a6d0ce4841e97f1cbb35c5179. All five PR workflows and five corresponding push workflows completed successfully. Merged main commit 3cfcb3aa8a3610335f0dfb194c73b50ed2fd0b2a reports the same tree. PR #3 was already merged when inspected; no merge initiated in this verification session.

| Gate | PR run | Evidence |
|---|---|---|
| Core | [49397864076](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49397864076) | Python 3.10, 3.12, 3.13: each 30 tests reported, 29 passed and 1 optional SaxonC skip |
| XQuery | [49397864392](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49397864392) | 2 passed |
| Native | [49397864208](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49397864208) | Android assembleDebug, assembleDebugAndroidTest and lintDebug successful; WPF, JavaFX, Qt and Qt offscreen smoke passed; emulator skipped |
| Studio | [49397864475](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49397864475) | 6 passed including drag/drop, keyboard, 320px reflow and axe; npm audit reported zero vulnerabilities |
| Package | [49397864111](https://github.com/Pierreg99/CryoPG-XML-Layout/actions/runs/49397864111) | Wheel/sdist built and installed, runtime audit no known vulnerabilities, checksum manifest verified |

Push runs: 49397728663 (core), 49397728653 (XQuery), 49397728591 (native), 49397728711 (browser), 49397728584 (package), all successful.

Artifact receipts: Android debug evidence 16812297526, uploaded zip SHA-256 24f0d61c452cd2aa13b10b8e5dbf283fe210acecbb6d80ac80ce93a00a5cc3cb; Python distributions 16810308843, uploaded zip SHA-256 338ff394dc50991905edf2c4724213e1ae8da75b98322d32ffe3a3e819c68447. These are zip digests reported by GitHub, not independently downloaded/rehashed APK or wheel digests.

Phases 040, 060 and 099 verified within automatic test scope. 99/100 implemented or historically verified; phase 100 remains OPEN. Manual emulator/device tests, screen-reader/desktop UI review, native dependency security review, licensing/signing and explicit release approval remain required. No publication or source-code changes in this verification session. Main post-merge runs tracked separately.
