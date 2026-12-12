import time, random
from Heroes import Mag, Goblin, Orc, Vampire, Vibecoder, Skeleton, Troll, Werewolf, Dragon
from Func import Potion

class Game:
    def __init__(self, hero, inventory):
        self.hero = hero
        self.inventory = inventory
    def start(self, enemy):
        print(f"Бой начинается! {self.hero.name()} против {enemy.name()}!")
        while self.hero.is_alive() and enemy.is_alive():
            print(f"Ваше HP: {self.hero.get_hp()}/{self.hero.mhp()} | HP Врага {enemy.get_hp()}/{enemy.mhp()}")
            if isinstance(self.hero, Mag):
                print(f"Мана: {self.hero.getmana()}")
            print("\nВыберите действие:")
            print("1. Обычная атака")
            print("2. Спец. атака / Заклинание")
            print("3. Использовать предмет")
            print("4. Посмотреть характеристики")
            print("5. Побегать глазами по комнате")
            try:
                choice = int(input("Ваш выбор (1-5): "))
            except ValueError:
                print("Ошибка! Введите цифру от 1 до 5.")
                continue
            if choice == 1:
                self.hero.attack(enemy, 1)
            elif choice == 2:
                self.hero.attack(enemy, 2)
            elif choice == 3:
                if self.inventory.getinv():
                    try:
                        potion_idx = int(input("Введите номер зелья (0 для отмены): "))
                        if potion_idx > 0:
                            self.inventory.useitem(potion_idx, self.hero)
                    except ValueError:
                        print("Неверно!")
                        continue
            elif choice == 4:
                print(f"\n--- Характеристики персонажа ---")
                print(f"Имя: {self.hero.name()}")
                print(f"Уровень: {self.hero._level}")
                print(f"Опыт: {self.hero._xp}")
                print(f"HP: {self.hero.get_hp()}/{self.hero.mhp()}")
                print(f"Урон: {self.hero.dmg()}")
                print("--------------------------------")
                continue
            elif choice == 5:
                self.explore()
                continue
            else:
                print("Неверный пункт меню!")
                continue
            if not enemy.is_alive():
                print(f"Победа! Вы победили {enemy.name()}!")
                self.hero.lvlup(enemy.get_xp())
                break
            if isinstance(enemy, Goblin):
                enemy.attack(self.hero, self.inventory)
            else:
                enemy.attack(self.hero)
            if not self.hero.is_alive():
                print("Вы погибли.. Как досадно! Игра окончена!")
                return False
        return True
    def play(self):
        def Vampi():
            Vampir = Vampire("Вампир")
            if not self.start(Vampir):
                return
            print("Вы отдыхаете и идёте дальше.. Но тут замечаете нового противника..!")
            time.sleep(1.5)
            if hasattr(self.hero, "respow"):
                self.hero.respow()
        def Orci():
            Orcc = Orc("Орк")
            if not self.start(Orcc):
                return
            print("Вы отдыхаете и идёте дальше.. Но тут замечаете нового противника..!")
            time.sleep(1.5)
            if hasattr(self.hero, "respow"):
                self.hero.respow()
        def gobi():
            goblin = Goblin("Гоблин")
            if not self.start(goblin):
                return
            print("Вы отдыхаете и идёте дальше.. Но тут замечаете нового противника..!")
            time.sleep(1.5)
            if hasattr(self.hero, "respow"):
                self.hero.respow()
        def Vibi():
            vib = Vibecoder("Вайбкодер")
            if not self.start(vib):
                return
            print("Вы отдыхаете и идёте дальше.. Но тут замечаете нового противника..!")
            time.sleep(1.5)
            if hasattr(self.hero, "respow"):
                self.hero.respow()
        def Skeli():
            skel = Skeleton("Скелет")
            if not self.start(skel):
                return
            print("Вы отдыхаете и идёте дальше.. Но тут замечаете нового противника..!")
            time.sleep(1.5)
            if hasattr(self.hero, "respow"):
                self.hero.respow()
        def Troli():
            tro = Troll("Тролль")
            if not self.start(tro):
                return
            print("Вы отдыхаете и идёте дальше.. Но тут замечаете нового противника..!")
            time.sleep(1.5)
            if hasattr(self.hero, "respow"):
                self.hero.respow()
        def Wolfi():
            Wol = Werewolf("Оборотень")
            if not self.start(Wol):
                return
            print("Вы отдыхаете и идёте дальше.. Но тут замечаете нового противника..!")
            time.sleep(1.5)
            if hasattr(self.hero, "respow"):
                self.hero.respow()
        def Dragi():
            Drag = Dragon("Дракон")
            if not self.start(Drag):
                return
            print("")
            time.sleep(1.5)
            if hasattr(self.hero, "respow"):
                self.hero.respow()

        for i in range(0, 11):
            enemyChance = random.randint(1, 8)
            if enemyChance == 1 and self.hero.get_lvl() >= 1:
                gobi()
            elif enemyChance == 2 and self.hero.get_lvl() >= 1:
                Skeli()
            elif enemyChance == 3 and self.hero.get_lvl() >= 2:
                Orci()
            elif enemyChance == 4 and self.hero.get_lvl() >= 3:
                Vibi()
            elif enemyChance == 5 and self.hero.get_lvl() >= 3:
                Vampi()
            elif enemyChance == 6 and self.hero.get_lvl() >= 4:
                Wolfi()
            elif enemyChance == 7 and self.hero.get_lvl() >= 4:
                Troli()
            elif enemyChance == 8 and self.hero.get_lvl() >= 6 and i == 10:
                Dragi()
        print("Поздравляю! Вы полностью прошли арену и победили всех монстров!")
        print(f"Финальные характеристики героя {self.hero.name()}:")
        print(f"Уровень: {self.hero._level}")
        print(f"HP: {self.hero.get_hp()}/{self.hero.mhp()}")
        print(f"Урон: {self.hero.dmg()}")
    def explore(self):
        print("Вы увидели зелье, подвешенное к потолку...")
        time.sleep(1)
        chance = random.randint(1, 5)
        if chance < 3:
            print("Вы не настолько ловки чтобы его забрать...")
            print("Пропуск хода!")
            time.sleep(1)
        else:
            print("Удача! Вы схватили зелье!")
            self.inventory.additem(Potion())
            time.sleep(1)
