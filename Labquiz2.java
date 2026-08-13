import java.util.Scanner;
public class Labquiz2 {
    public static void main(String [] args){
        
        // 4 points for usage
        final double discount = 0.15;
        final int price = 5 ;

        // 6 points for usage
        Scanner sc = new Scanner(System.in);
        System.out.println(2+2+"hi"+2);

        // this is the interface for the client 12 points (2 points each)
        System.out.println("Welcome to Starbox Coffee");
        System.out.println("---------------------------");
        System.out.print("Please Enter your name for the coffee: ");
        String name = sc.nextLine();
        System.out.print("Hello "+name+ " What will be the size of your cup?: ");
        String cup = sc.nextLine();
        System.out.print("What will be the flavor of your coffee?: ");
        String flavor = sc.nextLine();
        System.out.print("How hot is your coffee in celsius: ");
        double temperature = sc.nextDouble();
        System.out.print("How many cups for this order: ");
        int many = sc.nextInt();
        System.out.print("How much is your money: ");
        int money = sc.nextInt();

        // logic for the coffee calculation 10 points
        int total = price * many;
        double discounted = total * discount;
        double subtotal = total - discounted;
        double change = money - subtotal;


        
        // output for the receipt 10 points
        System.out.println("----------RECIEPT--------------");
        System.out.println("Customer Name:"+name);
        System.out.println("Coffe Name:"+flavor);
        System.out.println("Quantity:"+many);
        System.out.println("Temperature:"+temperature);
        System.out.println("Cash Tendered:"+money);
        System.out.println("Total Before Discount:"+total);
        System.out.println("Discount Rate:"+discount);
        System.out.println("Less Discount:"+discounted);
        System.out.println("Total Price:"+subtotal);
        System.out.println("Change:"+change);
    }
}
