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
