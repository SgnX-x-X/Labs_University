import transport.*;

public class Main {
    public static void main(String[] args) {
        Transport transport = new Car("машина", 100);
        PriceThread pt = new PriceThread(transport);
        NamesThread nt = new NamesThread(transport);
        nt.setPriority(Thread.MIN_PRIORITY);
        pt.setPriority(Thread.MAX_PRIORITY);
        nt.start();
        pt.start();
    }

}
