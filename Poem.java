import java.util.Scanner;
public class poem {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print(" What is your name? ");
        String Line = sc.nextLine();
        System.out.print("What is your age? ");
        int b = sc.nextInt();
        System.out.print("What is your grade?");
        double c = sc.nextDouble();
        System.out.print("will you pass? ");
        boolean d = sc.nextBoolean();
        System.out.print("What is your bloodtype? ");
        char e = sc.next().charAt(0);
        System.out.println("---------------------------------");
        System.out.println("Your Name is:" + Line);
        System.out.println("Your Age is:" + b);
        System.out.println("Your Grade is:" + c);
        System.out.println("Passed:" + d);
        System.out.println("Your Blood Type is:" + e);

    }
}