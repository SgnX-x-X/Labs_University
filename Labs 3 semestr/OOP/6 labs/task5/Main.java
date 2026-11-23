import transport.*;
import java.util.concurrent.ArrayBlockingQueue;
import java.util.concurrent.BlockingQueue;

public class Main {
    public static void main(String[] args) {
        BlockingQueue<Transport> queue = new ArrayBlockingQueue<>(5);

        String[] files = {
                "car1.txt",
                "car2.txt",
                "car3.txt",
                "car4.txt",
                "car5.txt"
        };

        for (String file : files) {
            Thread thread = new Thread(new FileTransportRunnable(file, queue));
            thread.start();
        }

        for (int i = 0; i < files.length; i++) {
            try {
                Transport transport = queue.take();
                System.out.println(transport.getMark());
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            }
        }
    }
}