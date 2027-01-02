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

    def testWorkdays2012(self):
        # 国办发明电〔2011〕45号：4月28日、9月29日上班，5月2日、10月8日为普通工作日
        self.assertIsNone(HolidayUtil.getHoliday(2012, 5, 2))
        self.assertIsNone(HolidayUtil.getHoliday(2012, 10, 8))
        self.assertTrue(HolidayUtil.getHoliday(2012, 4, 28).isWork())
        self.assertTrue(HolidayUtil.getHoliday(2012, 9, 29).isWork())

    def testWorkdays2013(self):
        # 国办发明电〔2012〕33号：4月7日、9月29日、10月12日上班
        holidays = HolidayUtil.getHolidaysByTarget(2013, 4, 4)
        self.assertEqual(["2013-04-04", "2013-04-05", "2013-04-06", "2013-04-07"], [h.getDay() for h in holidays])
        self.assertTrue(holidays[-1].isWork())
        holidays = HolidayUtil.getHolidaysByTarget(2013, 10, 1)
        self.assertEqual(["2013-09-29", "2013-10-12"], [h.getDay() for h in holidays if h.isWork()])
