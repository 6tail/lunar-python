# -*- coding: utf-8 -*-
import unittest
from lunar_python import Solar, Lunar


class NineStarTest(unittest.TestCase):

    def test1(self):
        lunar = Solar.fromYmd(1985, 2, 19).getLunar()
        self.assertEqual("六", lunar.getYearNineStar().getNumber())

    def test23(self):
        lunar = Lunar.fromYmd(2022, 1, 1)
        self.assertEqual('六白金开阳', lunar.getYearNineStar().toString())

    def test24(self):
        lunar = Lunar.fromYmd(2033, 1, 1)
        self.assertEqual('四绿木天权', lunar.getYearNineStar().toString())

    def test_lunar_time(self):
        for month, day in ((1, 10), (6, 20), (6, 22), (9, 1), (12, 20), (12, 21), (12, 31)):
            for hour in range(24):
                lunar = Solar.fromYmdHms(2021, month, day, hour, 30, 0).getLunar()
                self.assertEqual(lunar.getTimeNineStar().toString(), lunar.getTime().getNineStar().toString())
