# XML Masterclass · English

1. **Fundamentals:** Open examples/generic/layout.xml. Explain elements, attributes and well-formedness. Add a Card and run cryo-xml inspect.
2. **Namespaces:** Compare Android, XAML, FXML, SVG and XHTML. Identify qualified attributes and inspect each example with the CLI.
3. **Schema:** Run cryo-xml validate examples/generic/layout.xml schemas/layout.xsd. Remove the title attribute and observe the failure.
4. **Transformation:** Run cryo-xml transform examples/generic/layout.xml transforms/layout-to-text.xsl. Modify a text attribute and verify the output.
5. **Studio:** Start the local HTTP server as documented in the README. Edit XML, import and export a file, and inspect the export with the CLI.
6. **Security:** Verify rejection of a harmless DOCTYPE and malformed XML. Run unit tests. Explain why XSLT must be trusted.
7. **Native UI (extension):** Import fixtures into your own Android, WPF, JavaFX or Qt projects. Record toolchain and actual build output. Not automatically verified.
