import java.util.Scanner;

    public class main2 {

    public static void main(String[] args) {

        final int price = 25;

        Scanner sc = new Scanner(System.in);
        System.out.println(2+2+ "Hi" +2);

        System.out.println("Welcome to JazzChicken");
        System.out.println("-----------------------");
        System.out.println("Enter your name for the Chicken order: ");
        String name = sc.nextLine();
        System.out.println("Hello "+name+" What will be the chicken parts of your order:");
        String order = sc.nextLine();
        System.out.println("What will be the flavor of your chicken? Original or Spicy:");
        String flavor = sc.nextLine();
        System.out.println("How many chicken for this order:");
        int many = sc.nextInt();
        System.out.println("How much is your money:");
        int money = sc.nextInt();

        int total = price * many;
        double subtotal = total;
        double change = money - subtotal;

        System.out.println("--------RECIEFT---------");
        System.out.println("Customer name:" +name);
        System.out.println("How many order:" +order);
        System.out.println("What will be the flavor:" +flavor);
        System.out.println("How many Chicken:" +many);
        System.out.println("Change:" +change);


    }

    }    
