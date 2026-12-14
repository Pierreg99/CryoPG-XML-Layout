# XML Masterclass · Deutsch

1. **Grundlagen:** Öffne examples/generic/layout.xml. Erkläre Elemente, Attribute und Wohlgeformtheit. Füge einen Card-Knoten hinzu und führe cryo-xml inspect aus.
2. **Namespaces:** Vergleiche Android, XAML, FXML, SVG und XHTML. Welche Attribute sind qualifiziert? Inspiziere jedes Beispiel per CLI.
3. **Schema:** Führe cryo-xml validate examples/generic/layout.xml schemas/layout.xsd aus. Entferne das title-Attribut und beobachte den Fehler.
4. **Transformation:** Nutze cryo-xml transform examples/generic/layout.xml transforms/layout-to-text.xsl. Ändere das text-Attribut und überprüfe die Ausgabe.
5. **Studio:** Starte den lokalen HTTP-Server laut README. Bearbeite XML, importiere eine Datei, exportiere sie und überprüfe den Export mit der CLI.
6. **Security:** Prüfe die Ablehnung eines harmlosen DOCTYPE und beschädigten XML. Führe die Tests aus. Erkläre, weshalb XSLT nur aus vertrauenswürdigen Quellen verwendet werden darf.
7. **Native UI (Vertiefung):** Importiere die Beispiele in eigene Android-, WPF-, JavaFX- oder Qt-Projekte. Dokumentiere Toolchain und tatsächlichen Build. Nicht automatisch verifiziert.
