# -*- coding: utf-8 -*-
import unittest
from lunar_python import Lunar, LunarMonth, Solar


class LunarMonthTest(unittest.TestCase):

    def test(self):
        month = LunarMonth.fromYm(2023, 1)
        self.assertEqual(1, month.getIndex())
        self.assertEqual("甲寅", month.getGanZhi())

    def test1(self):
        month = LunarMonth.fromYm(2023, -2)
        self.assertEqual(3, month.getIndex())
        self.assertEqual("乙卯", month.getGanZhi())

    def test2(self):
        month = LunarMonth.fromYm(2023, 3)
        self.assertEqual(4, month.getIndex())
        self.assertEqual("丙辰", month.getGanZhi())

    def test3(self):
        month = LunarMonth.fromYm(2024, 1)
        self.assertEqual(1, month.getIndex())
        self.assertEqual("丙寅", month.getGanZhi())

    def test4(self):
        month = LunarMonth.fromYm(2023, 12)
        self.assertEqual(13, month.getIndex())
        self.assertEqual("乙丑", month.getGanZhi())

    def test5(self):
        month = LunarMonth.fromYm(2022, 1)
        self.assertEqual(1, month.getIndex())
        self.assertEqual("壬寅", month.getGanZhi())

    def test_new_moon_2057(self):
        self.assertEqual(29, LunarMonth.fromYm(2057, 8).getDayCount())
        self.assertEqual(30, LunarMonth.fromYm(2057, 9).getDayCount())
        for m, d, lm, ld in [(9, 27, 8, 29), (9, 28, 9, 1), (10, 27, 9, 30), (10, 28, 10, 1)]:
            solar = Solar.fromYmd(2057, m, d)
            lunar = solar.getLunar()
            self.assertEqual((lm, ld), (lunar.getMonth(), lunar.getDay()))
            self.assertEqual(solar.toYmd(), Lunar.fromYmd(2057, lm, ld).getSolar().toYmd())

    def test_new_moon_2097(self):
        self.assertEqual(29, LunarMonth.fromYm(2097, 6).getDayCount())
        self.assertEqual("2097-08-07", Lunar.fromYmd(2097, 7, 1).getSolar().toYmd())
