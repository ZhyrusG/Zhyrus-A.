import java.util.Scanner;

public class main {
    public static void main(String[] args){

    Scanner scanner = new Scanner(System.in);
    String Name;
    
    System.out.println("Type mo 'stop' to exit loop. ");

    while (true) {
        System.out.println("Enter your name: ");
        Name = scanner.nextLine();

        if (Name.equalsIgnoreCase("Stop")) {
            System.out.println("Tama , stop na.");
            break;

        }
        
        System.out.println("mali ka nanamn, lagi ka nalang mali.");

    }
    

    }
}