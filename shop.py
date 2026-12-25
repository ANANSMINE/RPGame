import random
import time
from Heroes import Warrior, Mag

class Magazine:
    def __init__(self, player):
        self.player = player
    def spawnShop(self):
        print("Вы нашли магазин!?")
        print("------------------")
        print("ВЫБЕРИ  ЧТО  КУПИШЬ")
        print("1. Меч из розового кварца. + 1 зар. атк.\n"
              "50М\n"
              "2. Шляпа архимага. +100 к мане\n"
              "45М\n"
              "3. Алмазный меч +20УР\n"
              "25М\n"
              "4. Крутой посох +15УР\n"
              "30М\n"
              "5. Вернуть товар\n"
              "6. Выйти из магазина.\n")
        print("------------------")
        try:
            buy = int(input())
        except ValueError:
            print("Ошибка!")
            return
        prices = {1: 50, 2: 45, 3: 25, 4: 30}
        if buy in prices:
            if not isinstance(self.player, (Warrior, Mag)):
                print("Торговец продаёт только воинам и магам.")
                return
            if self.player.get_money() < prices[buy]:
                print("Не хватает монет!")
                return
        if buy == 1:
            if isinstance(self.player, Warrior):
                print("Поздравляем с покупкой! Вы приобрели")
                print("Меч из розового кварца. -50М")
                print("Вы неспеша уходите из магазина...")
                time.sleep(1)
                self.player.add_charg_atk(1)
                self.player.isSword()
                self.player.kredit(50)

            elif isinstance(self.player, Mag):
                self.player.kredit(50)
                print("Ну и зачем? Ты же маг -50M")
                print("Вы уходите из магазина...")
                time.sleep(1)

        elif buy == 2:
            if isinstance(self.player, Warrior):
                self.player.kredit(45)
                print("Ну и зачем? Ты же воин -45M")
                print("Вы уходите из магазина...")
                time.sleep(1)

            elif isinstance(self.player, Mag):
                print("Поздравляем с покупкой! Вы приобрели")
                print("Шляпу архимага. -45М")
                print("Вы неспеша уходите из магазина...")
                time.sleep(1)
                self.player.kredit(45)
                self.player.add_mana(100)

        elif buy == 3:
            if isinstance(self.player, Warrior):
                print("Поздравляем с покупкой! Вы приобрели")
                print("Алмазный меч. -25M")
                print("Вы неспеша уходите из магазина...")
                time.sleep(1)
                self.player.kredit(25)
                self.player.up_dmg_alw(20)

            elif isinstance(self.player, Mag):
                print("Ну зачем? Ты же маг -25M")
                print("Вы уходите из магазина...")

        elif buy == 4:
            if isinstance(self.player, Warrior):
                self.player.kredit(30)
                print("Ну и зачем? Ты же воин -30")
                print("Вы уходите из магазина...")
                time.sleep(1)

            elif isinstance(self.player, Mag):
                print("Поздравляем с покупкой! Вы приобрели")
                print("Крутой посох. -30")
                print("Вы неспеша уходите из магазина...")
                time.sleep(1)
                self.player.kredit(30)
                self.player.up_dmg_alw(15)
        elif buy == 5:
            print("Мелким шрифтом читай что написано.")
            print("\033[3mВозврату не подлежит. \033[0m")
        elif buy == 6:
            print("Вы уходите...")
        else:
            print("Ошибка!")
            return