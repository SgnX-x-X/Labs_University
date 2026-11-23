package transport;

public class NamesRunnable implements Runnable {
    private TransportSynchronizer synchronizer;

    public NamesRunnable(TransportSynchronizer synchronizer) {
        this.synchronizer = synchronizer;
    }

    @Override
    public void run() {
        try {
            while (synchronizer.canPrintModel())
                synchronizer.printModel();
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }

    }
}
