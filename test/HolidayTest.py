# -*- coding: utf-8 -*-
import unittest

from lunar_python.util import HolidayUtil


class HolidayTest(unittest.TestCase):
    def test(self):
        holiday = HolidayUtil.getHoliday(2010, 1, 1)
        self.assertEqual("元旦节", holiday.getName())

        self.addCleanup(setattr, HolidayUtil, "_HolidayUtil__DATA_IN_USE", HolidayUtil._HolidayUtil__DATA_IN_USE)
        year = [h.getDay() for h in HolidayUtil.getHolidays(2010)]
        HolidayUtil.fix(None, "20100101~000000000000000000000000000")
        holiday = HolidayUtil.getHoliday(2010, 1, 1)
        self.assertIsNone(holiday)

        HolidayUtil.fix(None, "201001010120100101")
        days = ["2010-01-01", "2010-01-02", "2010-01-03"]
        self.assertEqual(days, [h.getDay() for h in HolidayUtil.getHolidays(2010, 1)])
        self.assertEqual(year, [h.getDay() for h in HolidayUtil.getHolidays(2010)])
        self.assertEqual(days, [h.getDay() for h in HolidayUtil.getHolidaysByTarget(2010, 1, 1)])

    def testNationalDayWorkdays(self):
        holidays = HolidayUtil.getHolidaysByTarget(2026, 10, 1)
        self.assertEqual(["2026-09-20", "2026-10-10"], [h.getDay() for h in holidays if h.isWork()])

    def testNationalDayAroundMidAutumn(self):
        holidays = HolidayUtil.getHolidaysByTarget("2017-10-01")
        self.assertEqual([
            "2017-09-30", "2017-10-01", "2017-10-02", "2017-10-03",
            "2017-10-05", "2017-10-06", "2017-10-07", "2017-10-08"
        ], [h.getDay() for h in holidays])
