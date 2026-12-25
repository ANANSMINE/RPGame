import time, random
from Heroes import Goblin, Orc, Vampire, Vibecoder, Skeleton, Troll, Werewolf, Dragon, Mag, Warrior, Elf, Dwarf, Demon, Undead, OrcPl
from Func import Inventory, Potion
from shop import Magazine
from Coridors import PCor

def create_hero():
    while True:
        choose = input("Здравствуй, путник, выбери желаемый класс:\n"
                       "1. Воин\n"
                       "2. Маг\n"
                       "3. Эльф\n"
                       "4. Дварф\n"
                       "5. Демон\n"
                       "6. Зомби\n"
                       "7. Орк\n")
        heroes = {
                       "1": Warrior, "Воин": Warrior,
                       "2": Mag, "Маг": Mag,
                       "3": Elf, "Эльф": Elf,
                       "4": Dwarf, "Дварф": Dwarf,
                       "5": Demon, "Демон": Demon,
                       "6": Undead, "Зомби": Undead,
                       "7": OrcPl, "Орк": OrcPl
        }
        if choose in heroes:
            break
        print("Не удалось!")

    print("Следующий шаг...")
    time.sleep(1)
    name = input("Как кликать тебя, о герой ")
    print("Принято...")
    time.sleep(1)
    print("Добро пожаловать, путник...")
    print("Перед Вами открываются врата...")
    time.sleep(1)
    return heroes[choose](name)


def create_game():
    hero = create_hero()
    inventory = Inventory()
    inventory.additem(Potion())
    inventory.additem(Potion())
    return Game(hero, inventory)


class Game:
    def __init__(self, hero, inventory):
        self.hero = hero
        self.inventory = inventory

    def start(self, enemy):
        print(self.hero)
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

    def fight(self, enemy):
        if not self.start(enemy):
            return False
        enemy.give_money(self.hero)
        print("Вы отдыхаете и идёте дальше..")
        time.sleep(1.5)
        if hasattr(self.hero, "respow"):
            self.hero.respow()
        return True

    def play(self):
        shop = Magazine(self.hero)
        cor = PCor(self)
        for i in range(21):
            chance = random.randint(1, 11)
            lvl = self.hero.get_lvl()

            if chance == 1:
                self.fight(Goblin("Гоблин"))
            elif chance == 2:
                self.fight(Skeleton("Скелет"))
            elif chance == 3 and lvl >= 2:
                self.fight(Orc("Орк"))
            elif chance == 4 and lvl >= 3:
                self.fight(Vibecoder("Вайбкодер"))
            elif chance == 5 and lvl >= 3:
                self.fight(Vampire("Вампир"))
            elif chance == 6 and lvl >= 4:
                self.fight(Werewolf("Оборотень"))
            elif chance == 7 and lvl >= 4:
                self.fight(Troll("Тролль"))
            elif chance == 8 and lvl >= 6:
                self.fight(Dragon("Дракон"))
            elif chance == 9:
                shop.spawnShop()
            elif chance == 10:
                cor.randCor()
            elif chance == 11:
                cor.directlyGo()

            if not self.hero.is_alive():
                return

        print("Поздравляю! Вы полностью прошли арену!")
        print(f"Финальные характеристики героя {self.hero.name()}:")
        print(f"Уровень: {self.hero.get_lvl()}")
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