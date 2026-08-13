import java.util.Scanner;

public class main1 {
    public static void main(String[] args) {

    final double discount = 0.15;
    final int price = 5 ;

    Scanner sc = new Scanner(System.in);
    System.out.println(2+2+"Hi"+2);

    System.out.println("Welcome to Starbox Coffee");
    System.out.println("-------------------------");
    System.out.print("Please Enter your name for the coffee: ");
    String name = sc.nextLine();
    System.out.print("Hello "+name+" What will be the size of your cup?: ");
    String cup = sc.nextLine();
    System.out.print("what will be the flavor of your coffee?: ");
    String flavor = sc.nextLine();
    System.out.print("How hot is your coffee in celsius: ");
    double temperature = sc.nextDouble();
    System.out.print("How many cups for this order?: ");
    int many = sc.nextInt();
    System.out.print("How much is your money?: ");
    int money = sc.nextInt();


    int total = price * many;
    double discounted = total + discount;
    double subtotal = total - discounted;
    double change = money - subtotal;

    System.out.println("RECIEFT");
    System.out.println("Customer Name:"+name);
    System.out.println("Coffee Name:"+flavor);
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