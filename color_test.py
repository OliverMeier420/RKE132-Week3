from colorama import Fore, Style
#Kirjuta programm, mis küsib kasutajalt tema lemmikvärvi ja väljastab selle põhjal tem temperamendi.

#punane --> energiline
#roosa --> romantik
#roheline --> rahulik
#sinine --> keskendunud
#muud --> imeline ükssarvik

color = input("sisesta oma lemmik värv!").lower() #PUNANE --> punane

# if color == "punane":
#     print("Sa oled energiline inimene!")
# elif color == "roosa":
#     print("Sa oled romantiline inimene!")
# elif color == "roheline":
#     print("Oled rahulik inimene!")
# elif color == "sinine":
#     print("Oled keskendunud inimene")
# else:
#     print("Oled imeline ükssarvik")

match color:
    case "punane":
        print(Fore.RED + "Sa oled energiline inimene!" + Style.RESET_ALL)
    case "roosa":
        print(Fore.MAGENTA + "Sa oled romantiline inimene!" + Style.RESET_ALL)
    case "roheline":
        print(Fore.GREEN + "Oled rahulik inimene!" + Style.RESET_ALL)
    case "sinine":
        print(Fore.BLUE + "Oled keskendunud inimene" + Style.RESET_ALL)
    case _:
        print(Fore.CYAN + "Oled imeline ükssarvik" + Style.RESET_ALL)