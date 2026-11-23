package transport;

import java.util.concurrent.locks.ReentrantLock;

public class NamesLockRunnable implements Runnable {
    private Transport transport;
    private ReentrantLock lock;

    public NamesLockRunnable(Transport transport, ReentrantLock lock) {
        this.transport = transport;
        this.lock = lock;
    }

    @Override
    public void run() {
        lock.lock();
        try {
            for (String name : transport.getModelNames()) {
                System.out.println("Модель: " + name);
            }
        } finally {
            lock.unlock();
        }
    }
}
