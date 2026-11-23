package transport;

import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;
import java.util.concurrent.BlockingQueue;

public class FileTransportRunnable implements Runnable {
    private String fileName;
    private BlockingQueue<Transport> queue;

    public FileTransportRunnable(String fileName, BlockingQueue<Transport> queue) {
        this.fileName = fileName;
        this.queue = queue;
    }

    @Override
    public void run() {
        try (BufferedReader reader = new BufferedReader(new FileReader(fileName))) {
            String mark = reader.readLine();
            Transport transport = new Car(mark, 3);
            queue.put(transport);
        } catch (IOException | InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }
}