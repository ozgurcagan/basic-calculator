"""Tkinter ile yazilmis kucuk bir hesap makinesi."""

import ast
import operator

ISLEMLER = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}
EN_FAZLA_KARAKTER = 60


def hesapla(metin):
    """Dort islem ve parantez iceren metni hesaplar.

    eval kullanmaz: sayilar ve dort islem disinda her sey ValueError verir.
    """
    metin = metin.replace(",", ".").replace("×", "*").replace("÷", "/").strip()
    if not metin or len(metin) > EN_FAZLA_KARAKTER:
        raise ValueError("Gecersiz islem")
    if any(k not in "0123456789.+-*/() " for k in metin):
        raise ValueError("Gecersiz karakter")
    # Python 007 gibi sayilari kabul etmez, bastaki sifirlar atilir.
    parcalar, sayi = [], ""
    for k in metin + " ":
        if k in "0123456789.":
            sayi += k
            continue
        if sayi:
            parcalar.append(_sayi_duzelt(sayi))
            sayi = ""
        parcalar.append(k)
    try:
        agac = ast.parse("".join(parcalar).strip(), mode="eval")
    except SyntaxError:
        raise ValueError("Gecersiz islem") from None
    return _coz(agac.body)


def _sayi_duzelt(sayi):
    """'007' -> '7', '000' -> '0', '.5' -> '0.5'"""
    if sayi.count(".") > 1 or sayi == ".":
        raise ValueError("Gecersiz sayi")
    tam, nokta, kesir = sayi.partition(".")
    return (tam.lstrip("0") or "0") + nokta + kesir


def _coz(dugum):
    if isinstance(dugum, ast.Constant) and type(dugum.value) in (int, float):
        return dugum.value
    if isinstance(dugum, ast.BinOp) and type(dugum.op) in ISLEMLER:
        return ISLEMLER[type(dugum.op)](_coz(dugum.left), _coz(dugum.right))
    if isinstance(dugum, ast.UnaryOp) and isinstance(dugum.op, (ast.UAdd, ast.USub)):
        deger = _coz(dugum.operand)
        return -deger if isinstance(dugum.op, ast.USub) else deger
    raise ValueError("Gecersiz islem")


def yaz(sonuc):
    """0.1+0.2 -> 0.3, 6/2 -> 3"""
    if isinstance(sonuc, int) and len(str(abs(sonuc))) <= 15:
        return str(sonuc)
    metin = f"{sonuc:.12g}"
    return "0" if metin == "-0" else metin


class HesapMakinesi:
    TUSLAR = [
        ["C", "(", ")", "⌫"],
        ["7", "8", "9", "/"],
        ["4", "5", "6", "*"],
        ["1", "2", "3", "-"],
        ["0", ".", "=", "+"],
    ]

    def __init__(self, form):
        import tkinter as tk

        self.tk = tk
        self.form = form
        self.yeni_hesap = False
        form.title("Hesap Makinesi")
        form.geometry("320x460")
        form.minsize(260, 380)

        self.giris_ekrani = tk.Frame(form)
        self.giris_ekrani.place(relx=0, rely=0, relwidth=1, relheight=1)
        self.baslat_dugmesi = tk.Button(
            self.giris_ekrani, text="BAŞLAT", command=self.baslat, font=("Arial", 14), padx=20, pady=10
        )
        self.baslat_dugmesi.place(relx=0.5, rely=0.5, anchor="center")
        self.baslat_dugmesi.focus_set()
        self.baslat_dugmesi.bind("<Return>", lambda olay: self.baslat())

        self.makine_ekrani = tk.Frame(form)
        for i in range(4):
            self.makine_ekrani.grid_columnconfigure(i, weight=1, uniform="sutun")
        for i in range(1, 6):
            self.makine_ekrani.grid_rowconfigure(i, weight=1, uniform="satir")

        self.metin = tk.StringVar()
        self.ekran = tk.Entry(
            self.makine_ekrani, textvariable=self.metin, font=("Arial", 24), width=1,
            borderwidth=5, relief="flat", justify="right", state="readonly", readonlybackground="white",
        )
        self.ekran.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=10, pady=16)

        renkler = {"C": ("#ff4d4d", "white"), "=": ("#2e7d32", "white")}
        self.dugmeler = {}
        for satir, tuslar in enumerate(self.TUSLAR, start=1):
            for sutun, tus in enumerate(tuslar):
                zemin, yazi = renkler.get(tus, ("white" if tus in "0123456789." else "#e6e6e6", "black"))
                dugme = tk.Button(
                    self.makine_ekrani, text=tus, font=("Arial", 14), bg=zemin, fg=yazi,
                    takefocus=False, command=lambda t=tus: self.bas(t),
                )
                dugme.grid(row=satir, column=sutun, sticky="nsew", padx=1, pady=1)
                self.dugmeler[tus] = dugme

    def baslat(self):
        self.giris_ekrani.place_forget()
        self.makine_ekrani.place(relx=0, rely=0, relwidth=1, relheight=1)
        self.form.bind("<Key>", self.klavye)
        self.ekran.focus_set()

    def klavye(self, olay):
        ozel = {"Return": "=", "KP_Enter": "=", "Escape": "C", "BackSpace": "⌫", "Delete": "C"}
        tus = ozel.get(olay.keysym, {",": "."}.get(olay.char, olay.char))
        if tus in self.dugmeler:
            self.bas(tus)
            return "break"
        return None

    def bas(self, tus):
        if tus == "=":
            self.esittir()
            return
        if tus == "C":
            self.metin.set("")
        elif self.yeni_hesap and (tus not in "+-*/" or self.metin.get() in ("Hata", "Sıfıra bölünmez")):
            # Sonuctan sonra rakam yeni hesap baslatir, islem sonuca devam eder.
            self.metin.set("" if tus in "⌫+*/)" else tus)
        elif tus == "⌫":
            self.metin.set(self.metin.get()[:-1])
        elif len(self.metin.get()) < EN_FAZLA_KARAKTER:
            self.metin.set(self.metin.get() + tus)
        self.yeni_hesap = False
        self.ekran.xview_moveto(1)

    def esittir(self):
        if not self.metin.get() or self.yeni_hesap:
            return
        try:
            self.metin.set(yaz(hesapla(self.metin.get())))
        except ZeroDivisionError:
            self.metin.set("Sıfıra bölünmez")
        except (ValueError, OverflowError):
            self.metin.set("Hata")
        self.yeni_hesap = True


def main():
    import tkinter as tk

    form = tk.Tk()
    HesapMakinesi(form)
    form.mainloop()


if __name__ == "__main__":
    main()
