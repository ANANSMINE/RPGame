import time
from Heroes import Mag, Warrior, Elf, Dwarf, Demon, Undead,OrcPl
from Func import Inventory, Potion
from Game import Game

spisok = ("Маг", "Воин", "Эльф", "Дварф", "Демон", "Зомби", "Орк", "1", "2", "3", "4", "5", "6", "7")
if __name__ == "__main__":
    while True:
        choose = str(input("Здравствуй, путник, выбери желаемый класс:\n"
                           "1. Воин\n"
                           "2. Маг\n"
                           "3. Эльф\n"
                           "4. Дварф\n"
                           "5. Демон\n"
                           "6. Зомби\n"
                           "7. Орк\n"))
        if choose in spisok:
            print("Следующий шаг...")
            time.sleep(1)
            name = str(input("Как кликать тебя, о герой "))
            print("Принято...")
            time.sleep(1)
            print("Добро пожаловать, путник...")
            print("Перед Вами открываются врата...")
            time.sleep(1)
            break
        elif choose not in spisok:
            print("Не удалось!")
        else:
            print("Не удалось!")
    if choose == "Воин" or choose == "1":
        hero = Warrior(name)
    elif choose == "Маг" or choose == "2":
        hero = Mag(name)
    elif choose == "Эльф" or choose == "3":
        hero = Elf(name)
    elif choose == "Дварф" or choose == "4":
        hero = Dwarf(name)
    elif choose == "Демон" or choose == "5":
        hero = Demon(name)
    elif choose == "Зомби" or choose == "6":
        hero = Undead(name)
    elif choose == "Орк" or choose == "7":
        hero = OrcPl(name)

    player_inventory = Inventory()
    player_inventory.additem(Potion())
    player_inventory.additem(Potion())
    game = Game(hero, player_inventory)
    game.play()