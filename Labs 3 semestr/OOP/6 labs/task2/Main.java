import transport.*;

public class Main {
    public static void main(String[] args) {
        Transport transport = new Car("машина", 100);
        TransportSynchronizer sync = new TransportSynchronizer(transport);

        Thread namesThread = new Thread(new NamesRunnable(sync));
        Thread priceThread = new Thread(new PriceRunnable(sync));

        priceThread.setPriority(Thread.MAX_PRIORITY);
        namesThread.setPriority(Thread.MIN_PRIORITY);
        namesThread.start();
        priceThread.start();
    }
}