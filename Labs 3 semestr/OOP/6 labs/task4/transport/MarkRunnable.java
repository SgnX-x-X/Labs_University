package transport;

public class MarkRunnable implements Runnable {
    private Transport transport;

    public MarkRunnable(Transport transport) {
        this.transport = transport;
    }

    @Override
    public void run() {
        System.out.println("Марка: " + transport.getMark());
    }
}
