import unittest

from hesapmakinesi import HesapMakinesi, hesapla, yaz

try:
    import tkinter as tk

    pencere = tk.Tk()
    pencere.destroy()
except Exception:
    tk = None


class HesapTesti(unittest.TestCase):
    def test_dogru_sonuclar(self):
        for metin, beklenen in {
            "2+3*4": "14", "(2+3)*4": "20", "6/2": "3", "7/2": "3.5", "0.1+0.2": "0.3", "-5+2": "-3",
            "007+1": "8", "000": "0", ".5+1": "1.5", "5.": "5", "1,5*2": "3", "2*-3": "-6", "10-0": "10",
            "0-0.0": "0", "100200300": "100200300",
        }.items():
            with self.subTest(metin):
                self.assertEqual(yaz(hesapla(metin)), beklenen)

    def test_gecersiz_girdi(self):
        for metin in ["", "2+", "1.2.3", ".", "()", "2(3)", "9**9", "7//2", "__import__('os')", "a", "1" * 61]:
            with self.subTest(metin), self.assertRaises(ValueError):
                hesapla(metin)

    def test_sifira_bolme(self):
        with self.assertRaises(ZeroDivisionError):
            hesapla("1/0")


@unittest.skipIf(tk is None, "ekran yok")
class PencereTesti(unittest.TestCase):
    def setUp(self):
        self.form = tk.Tk()
        self.makine = HesapMakinesi(self.form)
        self.makine.baslat_dugmesi.invoke()
        self.form.update()

    def tearDown(self):
        self.form.destroy()

    def yaz(self, tuslar):
        for tus in tuslar:
            self.makine.dugmeler[tus].invoke()
        return self.makine.metin.get()

    def test_dugmeler(self):
        self.assertEqual(self.yaz("12+3="), "15")
        self.assertEqual(self.yaz("*2="), "30")
        self.assertEqual(self.yaz("7"), "7")
        self.assertEqual(self.yaz("8⌫"), "7")
        self.assertEqual(self.yaz("C"), "")

    def test_hatadan_sonra_devam(self):
        self.assertEqual(self.yaz("1/0="), "Sıfıra bölünmez")
        self.assertEqual(self.yaz("4+4="), "8")
        self.assertEqual(self.yaz("C2+="), "Hata")
        self.assertEqual(self.yaz("+"), "")
        self.assertEqual(self.yaz("5"), "5")

    def test_klavye(self):
        self.makine.ekran.focus_force()
        self.form.update()
        for tus in ["9", "minus", "4", "Return"]:
            self.makine.ekran.event_generate(f"<Key-{tus}>")
        self.form.update()
        self.assertEqual(self.makine.metin.get(), "5")


if __name__ == "__main__":
    unittest.main()
