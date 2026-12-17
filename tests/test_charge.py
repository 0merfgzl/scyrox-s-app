"""Son şarj kaydı: kabloyla, başka yerde, kısa takma ve yarım kalan durumlar."""

import copy
import unittest
from unittest import mock

from scyrox_sapp import charge as C
from scyrox_sapp.device import Battery

KEY = "62:17"
H = 3600.0


def batt(percent, charging=False):
    return Battery(percent, charging, 4000)


class ChargeLogTests(unittest.TestCase):
    def setUp(self):
        self.store = {}
        for name, fn in (("charge_state", lambda key: copy.deepcopy(self.store.get(key, {}))),
                         ("set_charge_state", self.store.__setitem__)):
            patch = mock.patch.object(C.prefs, name, fn)
            patch.start()
            self.addCleanup(patch.stop)
        self.log = C.ChargeLog()

    def test_first_reading_is_not_a_charge(self):
        self.log.measured(KEY, batt(100), False, 0)
        self.assertIsNone(self.log.last(KEY))

    def test_cable_charge_has_exact_time(self):
        self.log.measured(KEY, batt(30), False, 0)
        self.log.plugged(KEY, 1 * H)
        self.log.measured(KEY, batt(35, True), True, 1 * H)
        self.log.unplugged(KEY, 3 * H)
        self.assertIsNone(self.log.last(KEY))                      # yüzde henüz bilinmiyor
        self.log.measured(KEY, batt(100), False, 3 * H + 2)
        self.assertEqual(self.log.last(KEY), C.Charge(3 * H, 100, False))

    def test_plugging_in_without_gaining_is_not_a_charge(self):
        self.log.measured(KEY, batt(30), False, 0)
        self.log.plugged(KEY, H)
        self.log.measured(KEY, batt(35, True), True, H)            # kabloda yüksek okunuyor
        self.log.unplugged(KEY, H + 5)
        self.log.measured(KEY, batt(30), False, H + 8)
        self.assertIsNone(self.log.last(KEY))

    def test_cable_wiggle_is_one_charge(self):
        self.log.measured(KEY, batt(30), False, 0)
        self.log.plugged(KEY, H)
        self.log.unplugged(KEY, 2 * H)
        self.log.plugged(KEY, 2 * H + 1)
        self.log.unplugged(KEY, 3 * H)
        self.log.measured(KEY, batt(90), False, 3 * H + 2)
        self.assertEqual(self.log.last(KEY), C.Charge(3 * H, 90, False))

    def test_charged_elsewhere_is_approximate(self):
        self.log.measured(KEY, batt(30), False, 0)
        self.log.measured(KEY, batt(100), False, 50 * H)
        self.assertEqual(self.log.last(KEY), C.Charge(50 * H, 100, True))

    def test_small_jitter_is_not_a_charge(self):
        self.log.measured(KEY, batt(30), False, 0)
        self.log.measured(KEY, batt(35), False, H)
        self.assertIsNone(self.log.last(KEY))

    def test_app_closed_while_charging(self):
        self.log.measured(KEY, batt(30), False, 0)
        self.log.plugged(KEY, H)
        self.log.measured(KEY, batt(30, True), True, H)            # uygulama / bilgisayar kapandı
        self.log.measured(KEY, batt(100), False, 20 * H)           # kablo çıkmış halde açıldı
        self.assertEqual(self.log.last(KEY), C.Charge(H, 100, True))

    def test_discharge_keeps_last_charge(self):
        self.test_cable_charge_has_exact_time()
        for i, percent in enumerate((95, 60, 30)):
            self.log.measured(KEY, batt(percent), False, (10 + i) * H)
        self.assertEqual(self.log.last(KEY), C.Charge(3 * H, 100, False))

    def test_mice_are_separate(self):
        self.test_cable_charge_has_exact_time()
        self.assertIsNone(self.log.last("62:2"))


if __name__ == "__main__":
    unittest.main()
