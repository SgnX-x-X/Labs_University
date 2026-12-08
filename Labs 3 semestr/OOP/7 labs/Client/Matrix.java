import java.io.Serializable;
import java.util.Random;

public class Matrix implements Serializable {
    private static final long serialVersionUID = 1L;

    private double[][] data;

    public Matrix(int rows, int cols) {
        if (rows <= 0 || cols <= 0) {
            throw new IllegalArgumentException("Размеры матрицы должны быть > 0");
        }
        data = new double[rows][cols];
        Random random = new Random();
        for (int i = 0; i < rows; i++) {
            for (int j = 0; j < cols; j++) {
                data[i][j] = random.nextDouble(-100, 100);
            }
        }
    }

    public int[] getSize() {
        int[] result = new int[2];
        result[0] = data.length;
        result[1] = data[0].length;
        return result;
    }

    public int getRows() {
        return data.length;
    }

    public int getCols() {
        return data[0].length;
    }

    public double getElement(int row, int col) {
        return data[row][col];
    }

    public void setElement(int row, int col, double value) {
        data[row][col] = value;
    }

    public static double sumOddElements(Matrix matrix) {
        if (matrix == null) {
            throw new IllegalArgumentException("Матрица не может быть null!");
        }
        double sum = 0;
        for (double[] row : matrix.data) {
            for (double v : row) {
                if (Math.abs((long) v) % 2 == 1) {
                    sum += v;
                }
            }
        }
        return sum;
        // return Arrays.stream(matrix.data)
        //         .flatMapToDouble(Arrays::stream)
        //         .filter(v -> Math.abs((long) v) % 2 == 1)
        //         .sum();
    }

    @Override
    public String toString() {
        StringBuilder sb = new StringBuilder();
        for (double[] row : data) {
            for (double val : row) {
                sb.append(String.format("%8.2f ", val));
            }
            sb.append("\n");
        }
        return sb.toString();
    }
}
