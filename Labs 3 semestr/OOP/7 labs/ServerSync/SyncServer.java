import java.io.IOException;
import java.io.ObjectInputStream;
import java.io.ObjectOutputStream;
import java.net.ServerSocket;
import java.net.Socket;

public class SyncServer {
    private static final int PORT = 5000;

    public static void main(String[] args) {
        System.out.println("Последовательный сервер запущен на порту " + PORT);

        try (ServerSocket serverSocket = new ServerSocket(PORT)) {
            while (true) {
                try (Socket client = serverSocket.accept();
                        ObjectOutputStream out = new ObjectOutputStream(client.getOutputStream());
                        ObjectInputStream in = new ObjectInputStream(client.getInputStream())) {

                    Matrix matrix = (Matrix) in.readObject();
                    double result = Matrix.sumOddElements(matrix);

                    out.writeDouble(result);
                    out.flush();
                } catch (IOException | ClassNotFoundException e) {
                    System.err.println("Ошибка при обработке клиента: " + e.getMessage());
                }
            }
        } catch (IOException e) {
            System.err.println("Ошибка запуска сервера: " + e.getMessage());
        }
    }
}
