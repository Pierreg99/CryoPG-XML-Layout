# Advanced XML Masterclass
## Native labs
Android: install JDK 17, Gradle 8.9 and SDK 35. Run gradle -p native/android assembleDebug lintDebug. With an emulator configured: gradle -p native/android connectedDebugAndroidTest. Change values-de/strings.xml and verify German localization.
WPF: on Windows with .NET 8 run dotnet run --project native/wpf/CryoXml.csproj. JavaFX: with JDK 21 run mvn -f native/javafx/pom.xml javafx:run. Qt 6: cmake -S native/qt -B build/qt && cmake --build build/qt; launch build/qt/cryo-xml-qt. Every app should change its status to Ready when Launch is clicked.
## Standards and assessment
1. XPath: cryo-xml-tools xpath examples/generic/layout.xml "count(/Layout/*)" → 3.
2. Relax NG: cryo-xml-tools rng examples/generic/layout.xml schemas/layout.rng → Valid.
3. Schematron: cryo-xml-tools sch examples/generic/layout.xml schemas/layout.sch → Valid; omit title → Invalid.
4. Mapping: cryo-xml-tools map examples/android/res/layout/activity_main.xml → two mapped elements, unmapped properties reported.
5. AI interface: cryo-xml-tools generate-local "Hello" schemas/layout.xsd --consent → valid XML. No consent → failure. Offline template, not an AI model.
6. SVG: cryo-xml-tools safe-svg examples/svg/layout.svg → static subset. script, image and event attributes must be rejected.
7. Studio: use the palette by keyboard and drag-and-drop; change preview profile. npm install and npx playwright install chromium; npm run test:browser.
Acceptance: record commands, exit codes and commit SHA. Mark unexecuted native tests NOT_RUN.
