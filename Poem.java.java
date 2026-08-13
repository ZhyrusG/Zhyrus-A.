import java.util.Scanner;
public class Poem {
    public static void main(String [] args){
     
        Scanner sc = new Scanner(System.in);
        System.out.print("What is your name? ");
        String a = sc.nextLine();
        System.out.print("What is your age? ");
        int b = sc.nextInt();
        System.out.print("What is your grade? ");
        double c = sc.nextDouble();
        System.out.print("Will you pass? ");
        boolean d = sc.nextBoolean();
        System.out.print("What is your bloodtype? ");
        char e = sc.next().charAt(0);
        System.out.println("----------------------");
        System.out.println("Your name is:" + a);
        System.out.println("Your age is:" + b);
        System.out.println("Your grade is:" + c);
        System.out.println("Passed:" + d);
        System.out.println("Your Blood Type:" + e);



        // System.out.println("Hi");
        // System.out.print("Hello");
        // System.out.print("\"Hello\"");
        // System.out.print("Hello \n");


    }
}
