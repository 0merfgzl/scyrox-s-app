"""Model / renk tablosu."""

import unittest

from scyrox_sapp.models import colors_for, lookup, with_color


class ColorTests(unittest.TestCase):
    def test_colors_for_model_family(self):
        self.assertEqual(colors_for(lookup(62, 2)), ["black", "white", "blue"])
        self.assertEqual(colors_for(lookup(62, 17)), ["black", "white", "blue", "pink"])
        self.assertEqual(colors_for(lookup(62, 1)), ["black", "white", "yellow"])
        self.assertEqual(colors_for(lookup(62, 14)), ["black", "white", "yellow", "pink"])
        self.assertEqual(colors_for(lookup(62, 6)), colors_for(lookup(62, 17)))

    def test_pink_models(self):
        """Pembe V8s (mid 5) ve pembe V6s (mid 6): sitenin ürün görsellerine göre."""
        v8s, v6s = lookup(62, 5), lookup(62, 6)
        self.assertEqual((v8s.name, v8s.color, v8s.layout.name, v8s.max_debounce), ("V8s", "pink", "3955", 15))
        self.assertEqual((v6s.name, v6s.color, v6s.layout.name, v6s.max_debounce), ("V6s", "pink", "3955", 15))

    def test_every_model_color_has_its_own_icon(self):
        """Her model + renk için hazır ikon var (V6s beyaz gibi aynı kasalılar V6 ikonunu kullanır)."""
        import os
        from scyrox_sapp.icons import assets_dir
        from scyrox_sapp.models import MODELS
        names = {f.lower() for f in os.listdir(assets_dir())}
        for m in MODELS.values():
            if m.name.startswith("("):            # desenli seri: hazır ikonu yok, çizilir
                continue
            stems = (f"{m.name}_{m.color}", f"{m.name.rstrip('s')}_{m.color}")
            self.assertTrue(any(s.lower() + ".ico" in names for s in stems), m)

    def test_with_color_keeps_everything_else(self):
        v6 = lookup(62, 2)
        blue = with_color(v6, "blue")
        self.assertEqual(blue.display_name, "Scyrox V6 Mavi")
        self.assertEqual((blue.layout, blue.max_dpi, blue.known), (v6.layout, v6.max_dpi, v6.known))


if __name__ == "__main__":
    unittest.main()
