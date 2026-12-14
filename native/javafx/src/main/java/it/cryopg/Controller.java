package it.cryopg;
import javafx.fxml.FXML;
import javafx.scene.control.Label;
public final class Controller {
    @FXML private Label status;
    @FXML private void launch() { status.setText("Ready"); }
}
