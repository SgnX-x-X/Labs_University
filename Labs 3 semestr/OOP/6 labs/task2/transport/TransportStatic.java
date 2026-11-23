package transport;

import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.io.PrintWriter;
import java.io.Reader;
import java.io.Writer;
import java.lang.reflect.Constructor;
import java.lang.reflect.InvocationTargetException;
import java.nio.charset.StandardCharsets;
import java.util.Locale;
import java.util.Scanner;

public class TransportStatic {

    public static void show(Transport transport) {
        String[] names = transport.getModelNames();
        double[] prices = transport.getAllModelsCost();

        for (int i = 0; i < names.length; i++) {
            System.out.println(names[i] + " : " + prices[i]);
        }
    }

    public static double getAvgCost(Transport transport) {
        if (transport == null) {
            throw new IllegalArgumentException("Транспортное средство не может быть null");
        }
        double[] prices = transport.getAllModelsCost();
        if (prices.length == 0) {
            throw new ArithmeticException("Отсутствуют модели, вычисление средней цены невозможно");
        }
        double sum = 0;
        for (double price : prices) {
            sum += price;
        }
        return sum / prices.length;
    }

    public static void outputTransport(Transport v, OutputStream out) throws IOException {
        DataOutputStream dos = new DataOutputStream(out);

        byte[] classBytes = v.getClass().getSimpleName().getBytes(StandardCharsets.UTF_8);
        dos.writeInt(classBytes.length);
        dos.write(classBytes);

        byte[] markBytes = v.getMark().getBytes(StandardCharsets.UTF_8);
        dos.writeInt(markBytes.length);
        dos.write(markBytes);

        int length = v.getModelsLength();
        dos.writeInt(length);

        String[] names = v.getModelNames();
        double[] prices = v.getAllModelsCost();

        for (int i = 0; i < length; i++) {
            byte[] nameBytes = names[i].getBytes(StandardCharsets.UTF_8);
            dos.writeInt(nameBytes.length);
            dos.write(nameBytes);
            dos.writeDouble(prices[i]);
        }
        dos.flush();
    }

    public static Transport inputTransport(InputStream in) throws IOException, IllegalArgumentException {
        DataInputStream dis = new DataInputStream(in);

        int stringlen = dis.readInt();
        byte[] buffer = new byte[stringlen];
        dis.readFully(buffer);
        String type = new String(buffer, StandardCharsets.UTF_8);

        stringlen = dis.readInt();
        buffer = new byte[stringlen];
        dis.readFully(buffer);
        String mark = new String(buffer, StandardCharsets.UTF_8);

        int modelsCount = dis.readInt();
        Transport transport;
        switch (type) {
            case "Car":
                transport = new Car(mark, 0);
                break;
            case "Motobike":
                transport = new Motobike(mark, 0);
                break;
            case "QuadBike":
                transport = new QuadBike(mark, 0);
                break;
            case "Moped":
                transport = new Moped(mark, 0);
                break;
            case "Scooter":
                transport = new Scooter(mark, 0);
                break;
            default:
                throw new IllegalArgumentException("Неизвестный тип");
        }

        for (int i = 0; i < modelsCount; i++) {
            int nameLen = dis.readInt();
            byte[] nameBytes = new byte[nameLen];
            dis.readFully(nameBytes);
            String name = new String(nameBytes, StandardCharsets.UTF_8);
            double cost = dis.readDouble();
            try {
                transport.addModel(name, cost);
            } catch (DuplicateModelNameException e) {
                System.err.println(e.getMessage());
            }
        }
        return transport;
    }

    public static void writeTransport(Transport v, Writer out) {
        PrintWriter writer = new PrintWriter(out);
        writer.printf("%s%n%s %d%n", v.getMark(), v.getClass().getSimpleName(), v.getModelsLength());

        double[] costs = v.getAllModelsCost();
        String[] names = v.getModelNames();
        for (int i = 0; i < names.length; i++) {
            writer.printf(Locale.US, "%.2f %s%n", costs[i], names[i]);
        }
        writer.flush();
    }

    public static Transport readTransport(Reader in) throws IOException {
        Scanner scanner = new Scanner(in);
        scanner.useLocale(Locale.US);
        String mark = scanner.nextLine();
        String type = scanner.next();

        Transport transport;

        switch (type) {
            case "Car":
                transport = new Car(mark, 0);
                break;
            case "Motobike":
                transport = new Motobike(mark, 0);
                break;
            case "Moped":
                transport = new Moped(mark, 0);
                break;
            case "Scooter":
                transport = new Scooter(mark, 0);
                break;
            case "QuadBike":
                transport = new QuadBike(mark, 0);
                break;
            default:
                throw new IllegalArgumentException("Неизвестный тип");
        }

        int length = scanner.nextInt();

        for (int i = 0; i < length; i++) {
            double cost = scanner.nextDouble();
            String name = scanner.nextLine().trim();
            try {
                transport.addModel(name, cost);
            } catch (DuplicateModelNameException e) {
                System.err.println(e.getMessage() + " пропуск этой модели");
            }
        }

        return transport;
    }

    public static Transport createByLink(String mark, int size, Transport transport) {
        if (transport == null) {
            return null;
        }
        Class<?> c = transport.getClass();
        try {
            Constructor<?> constructor = c.getConstructor(String.class, int.class);
            return (Transport) constructor.newInstance(mark, size);
        } catch (NoSuchMethodException e) {
            return null;
        } catch (IllegalAccessException | IllegalArgumentException | InvocationTargetException
                | InstantiationException e) {
            System.out.println("ошибка при создании объекта" + e.getMessage());
            return null;
        }
    }

    public static double getAvgCost(Transport... transports) {
        if (transports == null || transports.length == 0) {
            throw new IllegalArgumentException("отсутствуют транспортные средства");
        }
        double sum = 0;
        double count = 0;
        for (Transport transport : transports) {
            if (transport != null) {
                double[] costs = transport.getAllModelsCost();
                count += costs.length;
                for (double cost : costs) {
                    sum += cost;
                }
            }
        }
        if (count == 0) {
            throw new ArithmeticException("отсутствуют модели, вычисление средней цены невозможно");
        }
        return sum / count;
    }
}