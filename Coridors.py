import random
import time
from Func import Inventory, Potion, Rock
from Heroes import Goblin, Warrior
chanceEnemy = 30
chancePotion = 70
chanceRock = 100

class PCor:
    def __init__(self):
        pass
    def randCor(self):
        g = random.randint(1, 100)
        global chanceRock
        global chanceEnemy
        global chancePotion
        print("Вы сходили и нашли...")
        time.sleep(1.5)
        if g <= chanceEnemy:
            print("ГОБЛИНА")
            goblin = Goblin("Гоблин")
            if not self.start(goblin):
                return
            print("Вы отдыхаете и идёте дальше..")
            time.sleep(1.5)
            Warrior.respow()
        elif g < chancePotion and g > chanceEnemy:
            player_inv = Inventory()
            print("ЗЕЛЬЕ")
            chanceEnemy = min(90, chanceEnemy + 20)
            player_inv.additem(Potion())
        elif g < chanceRock and g > chancePotion:
            player_inv = Inventory()
            print("КАМЕНЬ")
            chanceEnemy = min(90, chanceEnemy + 20)
            player_inv.additem(Rock())
    def directlyGo(self):
        cor = random.randint(1,2)
        if cor == 1:
            print("На пути вам попалась огромная гора с длинным туннелем...")
            print("Что вы сделаете?")
            print("1. Пойду вперед")
            print("2. Поискать вещи возле коридора")
        elif cor == 2:
            print("На пути вам попалась огромная гора с длинным туннелем...")
            print("Что вы сделаете?")
            print("1. Пойду направо")
            print("2. Пойду налево")
        while True:
            choose = int(input())
            if choose > 2:
                print("Только 2, больше не дано")
                return
            elif choose == 1 and cor == 1:
                print("Вы просто прошли вперед, ничего нового")
                break
            elif choose == 1 and cor == 2:
                randcoridor = random.randint(1,2)
                if randcoridor == 1:
                    print("Вы просто прошли направо, ничего необычного")
                elif randcoridor == 2:
                    PCor.randCor()
            elif choose == 2:
                PCor.randCor()