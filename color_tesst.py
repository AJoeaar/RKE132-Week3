
from colorama import Fore, Style
#Kirjuta programm, mis küsib kasutajalt tema lemmikvärvi ja väljastab selle põhjal tema temperamendi.

#punane = energiline
#roosa = romantik
#roheline = rahulik 
#sinine = keskendunud (Locked-In = Keskendunud)
#aksel = Aksel?
#muu = üksarvik


color = input("Sisesta oma lemmikvärv:").lower() 

""" if color == "punane":
    print("Sa oled energiline!")
elif color == "roosa":
    print("Ma eeldan, et sa oled romantik!")
elif color == "roheline":
    print("Nii rahulik!")
elif color == "sinine":
    print("Nii Locked-In!")
else: 
    print("Sa oled üksarvik!") """

match color:
    case "punane":
        print(Fore.RED + "Sa oled energiline!" + Style.RESET_ALL)
    case "roosa":
        print(Fore.MAGENTA + "Sa oled vist romantik!" + Style.RESET_ALL)
    case "roheline":
        print(Fore.GREEN + "Nii rahulik!" + Style.RESET_ALL)
    case "sinine":
        print(Fore.BLUE + "Sa oled nii Locked-In!" + Style.RESET_ALL)
    case "aksel":
        print(Fore.RED + "Aksel?" + Style.RESET_ALL)
    case _:
        print(Fore.CYAN + "Sa oled üksarvik!" + Style.RESET_ALL)
    