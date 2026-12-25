import random
import time
from Func import Potion, Rock
from Heroes import Goblin

class PCor:
    def __init__(self, game):
        self.game = game
        self.chanceEnemy = 30
        self.chancePotion = 70
    def randCor(self):
        g = random.randint(1, 100)
        print("Вы сходили и нашли...")
        time.sleep(1.5)
        if g <= self.chanceEnemy:
            print("ГОБЛИНА")
            goblin = Goblin("Гоблин")
            if not self.game.fight(goblin):
                return
        elif g < self.chancePotion and g > self.chanceEnemy:
            print("ЗЕЛЬЕ")
            chanceEnemy = min(90, self.chanceEnemy + 20)
            self.game.inventory.additem(Potion())
            return
        else:
            print("КАМЕНЬ(я не дам...)")
            self.game.inventory.additem(Rock())
            chanceEnemy = min(90, self.chanceEnemy + 20)
            return
    def directlyGo(self):
        cor = random.randint(1,2)
        print("На пути вам попалась огромная гора с длинным туннелем...")
        print("Что вы сделаете?")
        if cor == 1:
            print("1. Пойду вперед")
            print("2. Поискать вещи возле коридора")
        elif cor == 2:
            print("1. Пойду направо")
            print("2. Пойду налево")
        while True:
            try:
                choose = int(input())
            except:
                print("А вот нечего было сломать пытаться")
                break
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
                    self.randCor()
            elif choose == 2:
                self.randCor()