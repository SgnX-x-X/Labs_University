import java.io.IOException;
import java.io.ObjectInputStream;
import java.io.ObjectOutputStream;
import java.net.Socket;
import javafx.application.Application;
import javafx.geometry.Insets;
import javafx.scene.Scene;
import javafx.scene.control.Alert;
import javafx.scene.control.Button;
import javafx.scene.control.ComboBox;
import javafx.scene.control.Label;
import javafx.scene.control.TextArea;
import javafx.scene.control.TextField;
import javafx.scene.layout.HBox;
import javafx.scene.layout.VBox;
import javafx.scene.text.Font;
import javafx.stage.Stage;

public class ClientApp extends Application {

    private static final String HOST = "localhost";

    private TextField rowsField;
    private TextField colsField;
    private ComboBox<String> serverBox;
    private TextArea matrixArea;
    private Label resultLabel;

    @Override
    public void start(Stage stage) {
        rowsField = new TextField();
        rowsField.setPromptText("Строки");
        rowsField.setPrefWidth(80);

        colsField = new TextField();
        colsField.setPromptText("Столбцы");
        colsField.setPrefWidth(80);

        serverBox = new ComboBox<>();
        serverBox.getItems().addAll("SyncServer (5000)", "AsyncServer (5001)");
        serverBox.getSelectionModel().selectFirst();

        Button sendButton = new Button("Отправить");
        sendButton.setOnAction(e -> handleSend());

        HBox controls = new HBox(10,
                new Label("Строки:"), rowsField,
                new Label("Столбцы:"), colsField,
                serverBox, sendButton);

        matrixArea = new TextArea();
        matrixArea.setEditable(false);
        matrixArea.setFont(Font.font("Consolas", 13));
        matrixArea.setPrefRowCount(12);

        resultLabel = new Label("Сумма нечётных элементов: —");

        VBox root = new VBox(10, controls, new Label("Исходная матрица:"), matrixArea, resultLabel);
        root.setPadding(new Insets(12));

        stage.setTitle("Клиент — Матрица");
        stage.setScene(new Scene(root, 620, 380));
        stage.show();
    }

    private void handleSend() {
        Integer rows = parsePositiveInt(rowsField.getText(), "Строки");
        if (rows == null) {
            return;
        }
        Integer cols = parsePositiveInt(colsField.getText(), "Столбцы");
        if (cols == null) {
            return;
        }

        int port = serverBox.getSelectionModel().getSelectedIndex() == 0 ? 5000 : 5001;
        Matrix matrix = new Matrix(rows, cols);

        try (Socket socket = new Socket(HOST, port);
                ObjectOutputStream out = new ObjectOutputStream(socket.getOutputStream());
                ObjectInputStream in = new ObjectInputStream(socket.getInputStream())) {

            out.writeObject(matrix);
            out.flush();

            double sum = in.readDouble();

            matrixArea.setText(matrix.toString());
            resultLabel.setText(String.format("Сумма нечётных элементов: %.2f", sum));
        } catch (IOException e) {
            showError("Ошибка соединения с сервером на порту " + port + ":\n" + e.getMessage());
        }
    }

    private Integer parsePositiveInt(String text, String fieldName) {
        String trimmed = text.trim();
        if (trimmed.isEmpty()) {
            showError("Поле \"" + fieldName + "\" не должно быть пустым.");
            return null;
        }

        if (trimmed.matches("-?\\d+[.,]\\d+")) {
            showError("Поле \"" + fieldName + "\" должно содержать целое число, а не дробное.");
            return null;
        }

        int value;
        try {
            value = Integer.parseInt(trimmed);
        } catch (NumberFormatException e) {
            showError("Поле \"" + fieldName + "\" должно содержать целое число (буквы и символы недопустимы).");
            return null;
        }

        if (value <= 0) {
            showError("Поле \"" + fieldName + "\" должно быть положительным числом (> 0).");
            return null;
        }
        if ( value > 100){
            showError("Поле \"" + fieldName + "\" должно быть положительным числом <100.");
            return null;
        }

        return value;
    }

    private void showError(String message) {
        Alert alert = new Alert(Alert.AlertType.ERROR);
        alert.setTitle("Ошибка ввода");
        alert.setHeaderText(null);
        alert.setContentText(message);
        alert.showAndWait();
    }

    public static void main(String[] args) {
        launch(args);
    }
}
