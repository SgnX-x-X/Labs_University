import transport.*;
import java.util.concurrent.locks.ReentrantLock;

public class Main {
    public static void main(String[] args) {
        Transport transport = new Car("машина", 100);
        ReentrantLock lock = new ReentrantLock();

        Thread t1 = new Thread(new NamesLockRunnable(transport, lock));
        Thread t2 = new Thread(new PricesLockRunnable(transport, lock));

        t1.start();
        t2.start();
    }
}