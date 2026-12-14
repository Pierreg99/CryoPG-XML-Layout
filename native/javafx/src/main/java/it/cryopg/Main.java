package it.cryopg;
import javafx.application.Application;
import javafx.fxml.FXMLLoader;
import javafx.scene.Scene;
import javafx.stage.Stage;
public final class Main extends Application {
    public void start(Stage stage) throws Exception {
        stage.setScene(new Scene(FXMLLoader.load(Main.class.getResource("/main.fxml")), 420, 260));
        stage.setTitle("CryoPG XML Layout"); stage.show();
    }
    public static void main(String[] args) { launch(args); }
}
