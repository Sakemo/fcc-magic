package math_study;

import java.util.Scanner;

public class EuclideanDistance {
    public static void main(String[] args) {
        double x1, y1, x2, y2;
        Scanner reader = new Scanner(System.in);

        System.out.print("Enter coordinates for point A (x y): ");
        x1 = reader.nextDouble();
        y1 = reader.nextDouble();

        System.out.print("Enter coordinates for point B (x y): ");
        x2 = reader.nextDouble();
        y2 = reader.nextDouble();

        System.out.println("A(" + x1 + "," + y1 + ") : B(" + x2 + "," + y2 + ")");
        reader.close();

        // Euclidian Distance d=√(x1-x2)^2+(y1-y2)^2

        double power_x = Math.pow((x1-x2),2);
        System.out.println("(x1-x2)^2 = " + power_x);
        double power_y = Math.pow(y1-y2,2);
        System.out.println("(y1-y2)^2 = "+ power_y);

        double sum = power_x + power_y;
        double distance = Math.sqrt(sum);

        System.out.println("Euclidiane Distance between A & B = " + distance);
    }
}