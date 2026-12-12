class Potion:
    def __init__(self, heal_amount=30, name="Зелье лечения"):
        self._heal_amount = heal_amount
        self.name = name
    def use(self, character):
        character.heal(self._heal_amount)
class Rock:
    def __init__(self, dmgup_amount=10, name="Точильный камень"):
        self._dmgup_amount = dmgup_amount
        self.name = name
    def use(self, character):
        character.updmg(self._dmgup_amount)
class Inventory:
    def __init__(self):
        self._items = []
    def additem(self, item):
        self._items.append(item)
    def getinv(self):
        if not self._items:
            print("Пусто")
            return False
        print("Инвентарь:")
        for i, item in enumerate(self._items, 1):
            print(f"{i}. {item.name if hasattr(item, 'name') else 'Зелье лечения (30 HP)'}")
        return True
    def useitem(self, ind, character):
        if not self._items:
            print("Пусто")
            return False
        if 1 <= ind <= len(self._items):
            item = self._items[ind - 1]

            if item.name == "Зелье исцеления":
                if character.get_hp() >= character.mhp():
                    print("Здоровье уже максимальное!")
                    return False
            elif item.name == "Точильный камень":
                pass
            item.use(character)
            self._items.pop(ind - 1)
            print("Предмет использован и удален!")
            return True
        else:
            print("Неверный номер!")
            return False

    def remove_potion(self):
        for i, item in enumerate(self._items):
            if isinstance(item, Potion):
                self._items.pop(i)
                return True
        return False

