import unittest
from unittest.mock import Mock, patch

from Heroes import Character, Warrior, Mag, Elf, Undead, Troll, Werewolf, Skeleton
from shop import Magazine
from Coridors import PCor

class TestCh(unittest.TestCase):
    def setUp(self):
        self.character = Character("Тест", 100,100,10)

    def test_init_val(self):
        self.assertEqual(self.character.name(), "Тест")
        self.assertEqual(self.character.dmg(), 10)
        self.assertEqual(self.character.mhp(), 100)
        self.assertEqual(self.character.get_hp(), 100)
        self.assertEqual(self.character.get_lvl(), 1)
    def test_hp_v_minus(self):
        self.character.take_damage(150)
        self.assertEqual(self.character.get_hp(), 0)
    def test_isAlive(self):
        self.assertEqual(self.character.is_alive(), 100)
        self.character.take_damage(100)
        self.assertEqual(self.character.is_alive(), 0)
    def test_othil(self):
        self.character.take_damage(40)
        self.character.heal(80)
        self.assertEqual(self.character.get_hp(), 100)
    def test_lvl_one(self):
        self.character.lvlup(100)
        self.assertEqual(self.character.get_lvl(), 2)
        self.assertEqual(self.character.get_xp(), 0)
        self.assertEqual(self.character.mhp(), 120)
        self.assertEqual(self.character.dmg(), 15)
        self.assertEqual(self.character.get_hp(), 120)
    def test_updmg(self):
        import Heroes
        old_cnt, old_usd = Heroes.count, Heroes.isRockUsed
        Heroes.count = 3
        Heroes.isRockUsed = False
        self.character.updmg(10)
        self.assertEqual(self.character.dmg(), 20)
        self.assertTrue(Heroes.isRockUsed)
class tesWar(unittest.TestCase):
    def setUp(self):
        self.warr = Warrior("Воин")
        self.target = Character("Цель",100,100,5)
    def test_in_val(self):
        self.assertEqual(self.warr.get_hp(), 120)
        self.assertEqual(self.warr.mhp(), 120)
        self.assertEqual(self.warr.dmg(), 20)
        self.assertEqual(self.warr.counter, 1)
    @patch("Heroes.time.sleep")
    def test_normal_atk(self, _):
        self.warr.attack(self.target)
        self.assertEqual(self.target.get_hp(), 80)
    @patch("Heroes.time.sleep")
    def test_notnormal_atk(self, _):
        self.warr.attack(self.target, 2)
        self.assertEqual(self.target.get_hp(), 65)
        self.assertEqual(self.warr.counter, 0)
    @patch("Heroes.time.sleep")
    def test_arm_notNotmal_atk(self, _):
        class ArmTarg(Character):
            def __init__(self):
                super().__init__("Бронька",100,100,1)
                self.bronya = False
            def break_armor(self):
                self.bronya = True
        targ = ArmTarg()
        self.warr.attack(targ,2)
        self.assertTrue(targ.bronya)

class TestMag(unittest.TestCase):
    def setUp(self):
        self.mag = Mag("Маг")
        self.target = Character("Цель", 100, 100, 5)
    def test_init_stat_mana(self):
        self.assertEqual(self.mag.get_hp(), 80)
        self.assertEqual(self.mag.mhp(), 80)
        self.assertEqual(self.mag.dmg(), 15)
        self.assertEqual(self.mag.getmana(),100)
    @patch("Heroes.time.sleep")
    def test_staff_atk(self, _):
        self.mag.attack(self.target)
        self.assertEqual(self.target.get_hp(),85)
        self.assertEqual(self.mag.getmana(), 100)

    @patch("Heroes.time.sleep")
    def test_fireball_mana_damage(self, _):
        self.mag.attack(self.target, 2)
        self.assertEqual(self.target.get_hp(), 60)
        self.assertEqual(self.mag.getmana(), 70)

    @patch("Heroes.time.sleep")
    def test_fireball_mana_to_ten(self, _):
        self.mag._mana = 40
        self.mag.attack(self.target, 2)
        self.assertEqual(self.mag.getmana(), 10)
        self.assertEqual(self.target.get_hp(), 60)

class TestElf(unittest.TestCase):
    def setUp(self):
        self.elf = Elf("Эльф")

    def test_initial_stats(self):
        self.assertEqual((self.elf.get_hp(), self.elf.mhp(), self.elf.dmg()), (90, 90, 18))

    @patch("Heroes.random.randint", return_value=1)
    def test_dodge(self, _):
        self.elf.take_damage(30)
        self.assertEqual(self.elf.get_hp(), 90)

    @patch("Heroes.random.randint", return_value=2)
    def test_nododgee(self, _):
        self.elf.take_damage(30)
        self.assertEqual(self.elf.get_hp(), 60)

    @patch("Heroes.random.randint", return_value=4)
    def test_elf_defeat(self, _):
        self.elf.take_damage(100)
        self.assertEqual(self.elf.get_hp(), 0)


class TestUndead(unittest.TestCase):
    def setUp(self):
        self.undead = Undead("Андед")

    def test_initial_stats(self):
        self.assertEqual((self.undead.get_hp(), self.undead.mhp(), self.undead.dmg()), (110, 110, 15))

    @patch("Heroes.random.randint", return_value=2)
    def test_take_damage(self, _):
        self.undead.take_damage(20)
        self.assertEqual(self.undead.get_hp(), 90)

    @patch("Heroes.random.randint", return_value=1)
    def test_heals_after_damage(self, _):
        self.undead.take_damage(20)
        self.assertEqual(self.undead.get_hp(), 100)

    @patch("Heroes.random.randint", return_value=1)
    def test_notHealAfterKill(self, _): # Нот Хил Афтер кил еее
        self.undead.take_damage(110)
        self.assertEqual(self.undead.get_hp(), 0)

    @patch("Heroes.random.randint", return_value=1)
    def test_healing_max_hp(self, _):
        self.undead.take_damage(5)
        self.assertEqual(self.undead.get_hp(), 110)


class TestTroll(unittest.TestCase):
    def setUp(self):
        self.troll = Troll("Тролль")
        self.target = Character("Цель", 200, 200, 1)

    def test_in_stats(self):
        self.assertEqual((self.troll.get_hp(), self.troll.mhp(), self.troll.dmg()), (180, 180, 20))
        self.assertFalse(self.troll.regen_used)

    def test_attack_sixty_hp(self):
        self.troll.attack(self.target)
        self.assertEqual(self.target.get_hp(), 180)

    def test_rage_attack_sixty_hp(self):
        self.troll.take_damage(120)
        self.troll.attack(self.target)
        self.assertEqual(self.target.get_hp(), 165)

    def test_hyper_rage_Nheal_twice(self):
        self.troll.take_damage(165)
        self.troll.regen_used = True
        old_target_hp = self.target.get_hp()
        self.troll.attack(self.target)
        self.assertEqual(self.troll.get_hp(), 15)
        self.assertEqual(self.target.get_hp(), old_target_hp)

class TestWerewolf(unittest.TestCase):
    def setUp(self):
        self.werewolf = Werewolf("Волк")
        self.target = Character("Цель", 100, 100, 1)

    def test_init_stats(self):
        self.assertEqual((self.werewolf.get_hp(), self.werewolf.mhp(), self.werewolf.dmg()), (110, 110, 18))
        self.assertFalse(self.werewolf.bleed)

    @patch("Heroes.random.randint", return_value=2)
    def test_attack_nomoon_nbleeding(self, _):
        self.werewolf.moon = False
        self.werewolf.attack(self.target)
        self.assertEqual(self.target.get_hp(), 82)
        self.assertFalse(self.werewolf.bleed)

    @patch("Heroes.random.randint", return_value=2)
    def test_full_moon_damage(self, _):
        self.werewolf.moon = True
        self.werewolf.attack(self.target)
        self.assertEqual(self.target.get_hp(), 72)

    @patch("Heroes.random.randint", return_value=1)
    def test_first_bleeding_bleed_effect(self, _):
        self.werewolf.moon = False
        self.werewolf.attack(self.target)
        self.assertEqual(self.target.get_hp(), 82)
        self.assertTrue(self.werewolf.bleed)

class TestSkeleton(unittest.TestCase):
    def setUp(self):
        self.skeleton = Skeleton("Скелет")
        self.target = Character("Цель", 100, 100, 1)

    def test_initial_stats_and_xp(self):
        self.assertEqual((self.skeleton.get_hp(), self.skeleton.mhp(), self.skeleton.dmg()), (75, 75, 12))
        self.assertEqual(self.skeleton.get_xp(), 50)

    @patch("Heroes.random.randint", return_value=3)
    def test_attack_hit(self, _):
        self.skeleton.attack(self.target)
        self.assertEqual(self.target.get_hp(), 88)

    @patch("Heroes.random.randint", return_value=4)
    def test_attack_misses(self, _):
        self.skeleton.attack(self.target)
        self.assertEqual(self.target.get_hp(), 100)

    @patch("Heroes.random.randint", return_value=1)
    def test_skeleton_avoidDMG(self, _):
        self.skeleton.take_damage(20)
        self.assertEqual(self.skeleton.get_hp(), 75)

    @patch("Heroes.random.randint", return_value=2)
    def test_skeleton_takeDMG(self, _):
        self.skeleton.take_damage(20)
        self.assertEqual(self.skeleton.get_hp(), 55)

    @patch("Heroes.random.randint", return_value=5)
    def test_skeletonDEFEAT(self, _):
        self.skeleton.take_damage(100)
        self.assertEqual(self.skeleton.get_hp(), 0)

class testShop(unittest.TestCase):
    def setUp(self):
        self.hero = Character("Игрок", 100, 100, 2)
        hero.add_money(1000)

        self.mag = Magazine(self.hero)
    @patch("Magazine.buy", return_value=1)
    def test_kredit(self,mock_buy):
        self.assertEqual(self.hero.get_money(), 950)
        mock_buy.assert_called_once()