import java.io.IOException;
import java.io.ObjectInputStream;
import java.io.ObjectOutputStream;
import java.net.ServerSocket;
import java.net.Socket;

public class AsyncServer {
    private static final int PORT = 5001;

    public static void main(String[] args) {
        System.out.println("Параллельный сервер запущен на порту " + PORT);

        try (ServerSocket serverSocket = new ServerSocket(PORT)) {
            while (true) {
                Socket client = serverSocket.accept();
                new Thread(() -> handleClient(client)).start();
            }
        } catch (IOException e) {
            System.err.println("Ошибка запуска сервера: " + e.getMessage());
        }
    }

    private static void handleClient(Socket client) {
        try (Socket socket = client;
                ObjectOutputStream out = new ObjectOutputStream(socket.getOutputStream());
                ObjectInputStream in = new ObjectInputStream(socket.getInputStream())) {

            Matrix matrix = (Matrix) in.readObject();
            double result = Matrix.sumOddElements(matrix);

            out.writeDouble(result);
            out.flush();

        } catch (IOException | ClassNotFoundException e) {
            System.err.println("Ошибка при обработке клиента: " + e.getMessage());
        }
    }
}
