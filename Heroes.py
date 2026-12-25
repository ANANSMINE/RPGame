import random, time, json, requests
from abc import abstractmethod
isRockUsed = False
count = 3
class Character:
    def __init__(self, name, hp, mhp, dmg):
        self._name = name
        self._hp = hp
        self._mhp = mhp
        self._dmg = dmg
        self._level = 1
        self._xp = 0
        self._money = 0
        self._chargedAtk = 1
    def add_money(self, kolvo):
        self._money += kolvo
    def add_charg_atk(self,kolichestvo):
        self._chargedAtk += kolichestvo
    def kredit(self, kolichestvo):
        self._money -= kolichestvo
    def name(self):
        return (self._name)
    def get_hp(self):
        return (self._hp)
    def mhp(self):
        return (self._mhp)
    def dmg(self):
        return (self._dmg)
    @abstractmethod
    def attack(self, target, *args):
        pass
    def take_damage(self, damage):
        if damage < 0:
            return
        self._hp -= damage
        if self._hp < 0:
            self._hp = 0
        elif self._hp > self._mhp:
            self._hp = self._mhp
    def is_alive(self):
        if self._hp > 0:
            return self._hp
        elif self._hp == 0:
            return 0
    def heal(self, healing):
        if self._hp > 0:
            self._hp += healing
            if self._hp > self._mhp:
                self._hp = self._mhp
        else:
            print("Персонаж мертв, лечить поздно!")
    def updmg(self,dmgup):
        global isRockUsed
        global count
        isRockUsed = True
        if isRockUsed:
            if count == 3:
                self._dmg += 10
            if count == 0:
                self._dmg -= 10
    def up_dmg_alw(self,kolichestvo):
        self._dmg += kolichestvo
    def monetka(self,kolvo):
        self._money += kolvo
    def get_money(self):
        return self._money
    def lvlup(self, amount):
        self._xp += amount
        print(f"Вы получили {amount} XP. Всего опыта: {self._xp}")
        while True:
            needed_xp = 100 + (self._level - 1) * 50
            if self._xp >= needed_xp:
                self._xp -= needed_xp
                self._level += 1
                self._mhp += 20
                self._dmg += 5
                self._hp = self._mhp
                print(f"У вас повысился уровень! Теперь вы {self._level}-го уровня!")
                print(f"Характеристики улучшены: Макс. HP: {self._mhp}, Урон: {self._dmg}")
            else:
                break
    def get_xp(self):
        return self._xp
    def get_lvl(self):
        return self._level

class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, hp=120, mhp=120, dmg=20)
        self._level = 1
        self._xp = 0
        self.isDiSword = False
    def isSword(self):
        self.isDiSword = True
    def attack(self, target, attack=1):
        if attack == 1:
            target.take_damage(self.dmg())
            print(f"{self._name} наносит обычный удар мечом...")
            time.sleep(0.5)
        elif attack == 2 and self._chargedAtk > 0:
            self._chargedAtk -= 1
            if hasattr(target, "break_armor"):
                target.break_armor()
            target.take_damage(self.dmg() + 15)
            print(f"{self._name} наносит удар зачарованным мечом...")
            time.sleep(1)
            if self._chargedAtk == 1:
                print("Меч восстановил свои силы, но лишь на 1 раз...")
            elif self._chargedAtk == 0:
                print(f"{self._name} меч на время теряет свои чары...(перезаряжается в начале боя)")
        elif attack == 2 and self._chargedAtk == 0:
            print("Атаки иссякли...")
            return
    def respow(self):
        if self.isDiSword:
            self._chargedAtk = 2
        else:
            self._chargedAtk = 1
    def take_damage(self, damage):
        super().take_damage(damage)

class Mag(Character):
    def __init__(self, name):
        super().__init__(name, hp=80, mhp=80, dmg=15)
        self._mana = 100
        self._level = 1
        self._xp = 0
    def getmana(self):
        return self._mana
    def attack(self, target, attack=1):
        if attack == 1:
            target.take_damage(self.dmg())
            print(f"{self._name} маны нету... удар палкой!")
            time.sleep(0.5)
        elif attack == 2 and self._mana > 30:
            self._mana -= 30
            target.take_damage(self.dmg() + 25)
            print(f"{self._name} кастует фаерболл...")
            time.sleep(1)
            print(f"Успешно! -30 маны")
        elif attack == 2:
            print("Не хватает маны!")
    def take_damage(self, damage):
        super().take_damage(damage)
    def add_mana(self, kolichestvo):
        self._mana += kolichestvo

class Elf(Character):
    def __init__(self, name):
        super().__init__(name, hp=90, mhp=90, dmg=18)
    def take_damage(self, damage):
        if random.randint(1, 4) == 1:
            print("Эльф уклоняется от атаки!")
            return
        super().take_damage(damage)

class Dwarf(Character):
    def __init__(self, name):
        super().__init__(name, hp=150, mhp=150, dmg=20)
    def attack(self, target, attack=1):
        atck = random.randint(1,3)
        if atck == 1:
            print("Дворф выкопался за спиной и нанес критический удар")
            target.take_damage(self.dmg() * 1.5)
        else:
            print("Дворф бьёт со всей силы")
            target.take_damage(self.dmg())
    def take_damage(self, damage):
        print("Дворф крепко держит удар! -5 входящего урона")
        super().take_damage(damage - 5)

class Demon(Character):
    def __init__(self, name):
        super().__init__(name, hp=100, mhp=100, dmg=25)
    def attack(self, target,attack=1):
        if self._hp <= 30:
            self._dmg = 35
            print("Демоническая ярость усиливает атаку!")

        target.take_damage(self._dmg)
        print(f"{self._name} наносит демонический удар! {self._dmg} HP")
    def take_damage(self, damage):
        damag = random.randint(1,3)
        if damag == 1:
            print("Защита сработала! -5 входящего урона")
        else:
            super().take_damage(damage - 5)

class Undead(Character):
    def __init__(self, name):
        super().__init__(name, hp=110, mhp=110, dmg=15)
    def take_damage(self, damage,attack=1):
        super().take_damage(damage)
        hl = random.randint(1,5)
        if self._hp > 0 and hl == 1:
            self.heal(10)
            print("Зомбя восстанавливает 10 HP!")

class OrcPl(Character):
    def __init__(self, name):
        super().__init__(name, hp=130, mhp=130, dmg=20)

    def attack(self, target, attack=1):
        dmg = random.randint(1,10)
        damage = self._dmg + dmg
        target.take_damage(damage)
        print(f"{self._name} наносит мощный удар {damage} HP")


class Goblin(Character):
    def __init__(self, name):
        super().__init__(name, hp=60, mhp=60, dmg=10)
        self._xp = 40
        self._money = 1
    def attack(self, target, inventory=None):
        atkc = random.randint(1, 6)
        if  atkc ==  1 or atkc == 2 or atkc == 3 or atkc == 4 or atkc == 6:
            print("Гоблин замахивается и бьёт.. -10 хп")
            target.take_damage(self.dmg())
            time.sleep(0.5)
        elif atkc == 5:
            target.take_damage(self.dmg())
            print("Гоблин изворотился и украл Ваше зелье вместе с 10-ю хп! Будьте осторожнее...")
            if inventory is not None:
                inventory.remove_potion()
            time.sleep(1)
    def give_money(self, target):
        target.add_money(self._money)
        print(f"С монстра посыпались монетки. +{self._money}M")


class Orc(Character):
    def __init__(self, name):
        super().__init__(name, hp=100, mhp=100, dmg=15)
        self._xp = 70
        self._money = 2

    def attack(self, target,attack=1):
        atck = random.randint(1, 5)
        if atck == 1 or atck == 2 or atck == 3:
            print("Орк замахивается и бьет по вам рукой! - 15 хп")
            target.take_damage(self.dmg())
        elif atck == 4:
            print("Орк замахивается со всей силы! -20 хп")
            target.take_damage(self.dmg() + 5)
        elif atck == 5:
            print("Орк промахивается и вы лишь подлетаете! - 10 хп")
            target.take_damage(self.dmg() - 5)
    def give_money(self, target):
        target.add_money(self._money)
        print(f"С монстра посыпались монетки. +{self._money}M")

class Vampire(Character):
    def __init__(self, name):
        super().__init__(name, hp=120, mhp=120,dmg=5)
        self._xp = 135
        self._money = 4

    def attack(self, target,attack=1):
        atck = random.randint(1, 5)
        if atck == 1 or atck == 2 or atck == 3:
            print("Вампир бьет вас рукой! Неприятно! -15 хп")
            target.take_damage(self.dmg() * 3)
        elif atck == 4:
            print("Вампир вцепляется в вас клыками, высасывая кровь! Больно! -15 хп!")
            target.take_damage(self.dmg() + 10)
        elif atck == 5:
            print("Вампир натравляет на вас летучих мышей! Еще больнее! -15 хп")
            target.take_damage(self.dmg() + 10)
    def give_money(self, target):
        target.add_money(self._money)
        print(f"С монстра посыпались монетки. +{self._money}M")

class Vibecoder(Character):
    def __init__(self, name, model="qwen2.5:14b"):
        super().__init__(name, hp=50, mhp=50,dmg=20)
        self._xp = 90
        self._model = model
        self._money = 5

    def attack(self, target,attack=1):
        atck = random.randint(1,3)
        prompt = (
            f"Ты - ИИ-помощник врага в рпг игре(помогаешь персонажу вайбкодер) в текствой игре."
            f"Ты атакуешь игрока {target.name()}"
            f"Придумай короткую(4-9 слов) реплику про баги или что-то подобное, в зависимости от атаки"
            f"т.е если {atck} = 1, то враг наносит урон,если {atck} = 2 или 3, то не наносит."
        )
        schema = {
            "type": "object",
            "properties": {
                "phrase": {"type": "string"},
            },
            "required": ["phrase"]
        }

        try:
            resp = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": self._model,
                    "prompt": prompt,
                    "stream": False,
                    "format": schema,
                    "options": {
                        "temperature": 0.8
                    }
                },
                timeout=10
            )
            resp.raise_for_status()
            res = json.loads(resp.json()["response"])
            phr = res.get("phrase")
            damage = random.randint(5,25)
            if atck == 1:
                print(phr)
                print(f"ИИ создал атаку и нанёс {damage} урона")
                target.take_damage(damage)
            else:
                print(phr)
                print("ИИ прмахнулся")
        except Exception:
            print("Модель не запущена")
            pass
    def give_money(self, target):
        target.add_money(self._money)
        print(f"С монстра посыпались монетки. +{self._money}M")

class Skeleton(Character):
    def __init__(self, name):
        super().__init__(name, hp=75, mhp=75, dmg=12)
        self._xp = 50
        self.dodge = False
        self._money = 7

    def attack(self, target,attack=1):
        atck = random.randint(1, 4)

        if atck <= 3:
            print("Скелет бьёт вас ржавым мечом -12 HP")
            target.take_damage(self.dmg())
        else:
            print("Скелет бросает кость и.. промахивается!")

    def take_damage(self, damage):
        if random.randint(1, 5) == 1:
            print("Скелет рассыпается на кости и избегает удара!")
            return
        else:
            super().take_damage(damage)
            return
    def give_money(self, target):
        target.add_money(self._money)
        print(f"С монстра посыпались монетки. +{self._money}M")

class Troll(Character):
    def __init__(self, name):
        super().__init__(name, hp=180, mhp=180, dmg=20)
        self._xp = 110
        self.regen_used = False
        self._money = 10

    def attack(self, target,attack=1):
        if self._hp <= 60:
            damage = 35
            print("ТРОЛЛЬ ВПАДАЕТ В ЯРОСТЬ -35 HP")
            if self._hp <= 15:
                if not self.regen_used:
                    print("ТРОЛЛЬ ВПАДАЕТ В ГИПЕРЯРОСТЬ, ВОССТАНАВЛИВАЯ 20 ХП ")
                    self.heal(20)
                    self.regen_used = True
                else:
                    return
        else:
            damage = self.dmg()

        target.take_damage(damage)
    def give_money(self, target):
        target.add_money(self._money)
        print(f"С монстра посыпались монетки. +{self._money}M")

class Werewolf(Character):
    def __init__(self, name):
        super().__init__(name, hp=110, mhp=110, dmg=18)
        self._xp = 100
        self.bleed = False
        self.moon = random.choice([True, False])
        self._money = 25
    def attack(self, target,attack=1):
        damage = self.dmg()
        rnd = random.randint(1,4)
        if self.moon:
            damage += 10
            print("Полнолуние! Оборотень становится сильнее!")
        target.take_damage(damage)
        if rnd == 1 and self.bleed == False:
            self.bleed = True
            print("Оборотень оставляет кровоточащую рану!")
        elif rnd == 1 and self.bleed == True:
            target.take_damage(15)
            print("Оборотень усиливает кровотечение! -15 HP")
            self.bleed = False
    def give_money(self, target):
        target.add_money(self._money)
        print(f"С монстра посыпались монетки. +{self._money}M")

class Dragon(Character):
    def __init__(self, name):
        super().__init__(name, hp=250, mhp=250, dmg=25)
        self._xp = 200
        self.armor = True
        self.fire_counter = 0
        self.armcnt = 3
        self._money = 50
    def attack(self, target,attack=1):
        atck = random.randint(1, 5)

        if atck == 1 and self.fire_counter > 0:
            damage = 45
            print("ДРАКОН ИЗВЕРГАЕТ ОГОНЬ! -45 HP")
            target.take_damage(damage)
            self.fire_counter = 0

        elif atck == 2 or atck == 3 or atck == 4:
            print("Дракон атакует когтями! -25 HP")
            target.take_damage(self.dmg())
        else:
            print("Дракон готовит огненное дыхание...")
            self.fire_counter += 1

    def break_armor(self):
        if self.armor:
            self.armor = False
            print("БРОНЯ ДРАКОНА РАЗРУШЕНА!")

    def take_damage(self, damage):
        if self.armor:
            damage = max(0, damage - 8)
            self.armcnt -= 1
            print(f"Чешуя дракона поглощает 8 урона! Осталось зарядов брони: {self.armcnt}")
            if self.armcnt <= 0:
                self.break_armor()

        super().take_damage(damage)
    def give_money(self, target):
        target.add_money(self._money)
        print(f"С монстра посыпались монетки. +{self._money}M")