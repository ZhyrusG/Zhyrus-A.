import time
import os

lyrics = [
    "Tila tayong dalawa ay sabik na sabik", 
    "Gusto ko ikaw lang ang maka tabi sa bed",
    "Baby sabihin mo sakin kung anong gusto mong gawin", 
    "Lahat ng pangarap ngayonng gabi ating tutuparin",
    "Lasapin natin ang sarap ng bawat halik",
    "Isipin natin na hindi na mababalik",
    "Mga nangyare ngayon gabi","",
    "Alam moba pag kasama kita nakakalimutan ko",
    "ang mga daladala kong problema",
    "Habang kasama kang tumotoma",
    "Sabay tayong dalawa nag papaangat ng tama", 
]

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def display_Lyrics():
    clear_screen()
    print("Lyrics of the song:\n")
    for line in lyrics:
        for char in line:
            print(char, end='', flush=True)
            time.sleep(0.05)
        print()
        time.sleep(0.5)

if __name__ == "__main__":
    display_Lyrics()
                 