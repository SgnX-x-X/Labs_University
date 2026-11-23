package transport;

public class PriceRunnable implements Runnable {
    private TransportSynchronizer synchronizer;

    public PriceRunnable(TransportSynchronizer synchronizer) {
        this.synchronizer = synchronizer;
    }

    @Override
    public void run() {
        try {
            while (synchronizer.canPrintPrice())
                synchronizer.printPrice();
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }
}
