import java.io.FileReader;
import java.io.FileWriter;
import java.io.IOException;
import java.lang.reflect.Constructor;
import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;

import transport.*;

public class Main {
    // task1
    public static void main(String[] args) {
        if (args.length < 4) {
            System.out.println("Ошибка! Укажите: ИмяКласса ИмяМетода НазваниеМодели НоваяЦена");
            return;
        }
        try {
            Class<?> c = Class.forName(args[0]);
            Constructor<?> constructor = c.getDeclaredConstructor(String.class,
                    int.class);
            Transport transport = (Transport) constructor.newInstance("марка", 5);
            Method method = c.getMethod(args[1], String.class, double.class);
            method.invoke(transport, args[2], Double.parseDouble(args[3]));
            System.out.println("Класс: " + transport.getClass().getSimpleName());
            System.out.println("Марка: " + transport.getMark());
            TransportStatic.show(transport);
        } catch (ClassNotFoundException e) {
            System.err.println("Задан неверный класс:" + e.getMessage());
        } catch (InstantiationException | IllegalAccessException e) {
            System.err.println("Ошибка создания объекта:" + e.getMessage());
        } catch (NoSuchMethodException e) {
            System.err.println("Не найден метод:" + e.getMessage());
        } catch (InvocationTargetException e) {
            Throwable cause = (e.getCause() != null) ? e.getCause() : e;
            System.err.println("Ошибка при выполнении метода: " + cause.getMessage());
        }
    }
    // task2
    // public static void main(String[] args) {
    // Transport oldTransport = new Motobike("old", 5);
    // Transport newTransport = TransportStatic.createByLink("created", 9,
    // oldTransport);
    // System.out.println("Класс созданного объекта:" +
    // newTransport.getClass().getName());
    // }

    // task3-6
    // public static void main(String[] args) {
    // Transport[] transports = new Transport[5];
    // transports[0] = new Car("Машина", 6);
    // transports[1] = new Motobike("Мотоцикл", 5);
    // transports[2] = new Scooter("Скутер", 7);
    // transports[3] = new QuadBike("Квадроцикл", 6);
    // transports[4] = new Moped("Мопед", 6);

    // for (Transport transport : transports) {
    // System.out.println(transport);
    // }
    // System.out.println("средняя цена по всем моделям:" +
    // TransportStatic.getAvgCost(transports));
    // }

    // task7
    // public static void main(String[] args) {
    // Transport[] transports = new Transport[5];
    // transports[0] = new Car("Машина", 5);
    // transports[1] = new Motobike("Мотоцикл", 5);
    // transports[2] = new Scooter("Скутер", 5);
    // transports[3] = new QuadBike("Квадроцикл", 5);
    // transports[4] = new Moped("Мопед", 5);
    // for (Transport transport : transports) {
    // try (FileWriter out = new FileWriter(transport.getClass().getSimpleName() +
    // ".txt")) {
    // TransportStatic.writeTransport(transport, out);
    // } catch (IOException e) {
    // e.printStackTrace();
    // }
    // }
    // Transport[] fromFiles = new Transport[5];

    // for (int i = 0; i < transports.length; i++) {
    // try (FileReader in = new FileReader(transports[i].getClass().getSimpleName()
    // + ".txt")) {
    // fromFiles[i] = TransportStatic.readTransport(in);
    // System.out.println(fromFiles[i]);
    // } catch (IOException e) {
    // e.printStackTrace();
    // }
    // }

    // }
}
