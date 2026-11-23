package transport;

public class NamesThread extends Thread {
    private Transport transport;

    public NamesThread(Transport transport) {
        this.transport = transport;
    }

    @Override
    public void run() {
        String names[] = transport.getModelNames();
        for (String name : names) {
            System.out.println("Модель:" + name);
        }
    }
}
