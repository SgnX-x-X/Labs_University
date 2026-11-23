package transport;

public class PriceThread extends Thread {
    private Transport transport;

    public PriceThread(Transport transport) {
        this.transport = transport;
    }

    @Override
    public void run() {
        double[] costs = transport.getAllModelsCost();
        for (double cost : costs) {
            System.out.println("цена:" + cost);
        }
    }
}
