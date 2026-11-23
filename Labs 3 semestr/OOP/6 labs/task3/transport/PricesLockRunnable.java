package transport;

import java.util.concurrent.locks.ReentrantLock;

public class PricesLockRunnable implements Runnable {
    private Transport transport;
    private ReentrantLock lock;

    public PricesLockRunnable(Transport transport, ReentrantLock lock) {
        this.transport = transport;
        this.lock = lock;
    }

    @Override
    public void run() {
        lock.lock();
        try {
            for (double cost : transport.getAllModelsCost()) {
                System.out.println("Цена: " + cost);
            }
        } finally {
            lock.unlock();
        }
    }
}