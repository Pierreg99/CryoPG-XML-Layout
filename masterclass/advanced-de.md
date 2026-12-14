# Fortgeschrittene XML-Masterclass
## Native Laborübungen
Android: installiere JDK 17, Gradle 8.9 und SDK 35. Führe gradle -p native/android assembleDebug lintDebug aus. Auf einem konfigurierten Emulator: gradle -p native/android connectedDebugAndroidTest. Ändere den Titel in values-de/strings.xml und prüfe Deutsch.
WPF: unter Windows mit .NET 8 dotnet run --project native/wpf/CryoXml.csproj. JavaFX: mit JDK 21 mvn -f native/javafx/pom.xml javafx:run. Qt 6: cmake -S native/qt -B build/qt && cmake --build build/qt; starte build/qt/cryo-xml-qt. In jeder App soll Launch den Status auf Ready ändern.
## Standards und Prüfung
1. XPath: cryo-xml-tools xpath examples/generic/layout.xml "count(/Layout/*)" → 3.
2. Relax NG: cryo-xml-tools rng examples/generic/layout.xml schemas/layout.rng → Valid.
3. Schematron: cryo-xml-tools sch examples/generic/layout.xml schemas/layout.sch → Valid; ohne title → Invalid.
4. Mapping: cryo-xml-tools map examples/android/res/layout/activity_main.xml → zwei abgebildete Elemente, nicht abgebildete Attribute werden gemeldet.
5. KI-Schnittstelle: cryo-xml-tools generate-local "Hello" schemas/layout.xsd --consent → gültiges Layout. Ohne Zustimmung Fehler. Offline-Vorlage, kein KI-Modell.
6. SVG: cryo-xml-tools safe-svg examples/svg/layout.svg → statische SVG-Teilmenge. script, image und Eventattribute müssen abgelehnt werden.
7. Studio: verwende die Palette per Tastatur und Drag-and-drop, ändere die Vorschaugröße. npm install und npx playwright install chromium; npm run test:browser.
Abnahme: protokolliere Befehle, Exitcodes und Commit-SHA. Nicht ausgeführte native Tests als NOT_RUN kennzeichnen.
