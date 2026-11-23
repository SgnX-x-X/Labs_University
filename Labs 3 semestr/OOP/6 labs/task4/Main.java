import transport.*;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

public class Main {
    public static void main(String[] args) {
        Transport[] transports = {
                new Car("Машина", 100),
                new Motobike("Мотоцикл", 100),
                new Scooter("Скутер", 100),
                new Moped("Мопед", 100)
        };

        ExecutorService pool = Executors.newFixedThreadPool(2);

        for (Transport t : transports) {
            pool.submit(new MarkRunnable(t));
        }

        pool.shutdown();
    }
}