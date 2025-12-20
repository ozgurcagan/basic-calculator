
import tkinter as tr

form = tr.Tk()
form.title("Hesap Makinesi")
form.geometry("300x450")


giris_ekrani = tr.Frame(form)
giris_ekrani.place(relx=0, rely=0, relwidth=1, relheight=1)

makine_ekrani = tr.Frame(form)

def baslat():
    giris_ekrani.place_forget()
    makine_ekrani.place(relx=0, rely=0, relwidth=1, relheight=1)


btn_baslat = tr.Button(giris_ekrani, text="BASLAT", command=baslat, font=("Arial", 14), padx=20, pady=10)
btn_baslat.place(relx=0.5, rely=0.5, anchor="center")


for i in range(4):
    makine_ekrani.grid_columnconfigure(i, weight=1)
for i in range(6): 
    makine_ekrani.grid_rowconfigure(i, weight=1)

def buton1():
    ekran.insert(tr.END,"1")
def buton2():
    ekran.insert(tr.END,"2")
def buton3():
    ekran.insert(tr.END,"3")
def buton4():
    ekran.insert(tr.END,"4")
def buton5():
    ekran.insert(tr.END,"5")
def buton6():
    ekran.insert(tr.END,"6")
def buton7():
    ekran.insert(tr.END,"7")
def buton8():
    ekran.insert(tr.END,"8")
def buton9():
    ekran.insert(tr.END,"9")
def buton0():
    ekran.insert(tr.END,"0")
def butonplus():
    ekran.insert(tr.END,"+")
def butoneksi():
    ekran.insert(tr.END,"-")
def butonecarpi():
    ekran.insert(tr.END,"*")
def butonebolu():
    ekran.insert(tr.END,"/")

def butontemizle():
    ekran.delete(0, tr.END)

def butoneit():
    try:
        denklem = ekran.get()
        sonuc = eval(denklem)
        ekran.delete(0, tr.END)
        ekran.insert(tr.END, str(sonuc))
    except:
        ekran.delete(0, tr.END)
        ekran.insert(tr.END, "Hata")

ekran = tr.Entry(makine_ekrani, font=("Arial", 24), borderwidth=5, relief="flat", justify="right")
ekran.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=10, pady=20)

btn_params = {"font": ("Arial", 14), "width": 5, "height": 2}

tr.Button(makine_ekrani, text="C", command=butontemizle, bg="#ff4d4d", fg="white", **btn_params).grid(row=1, column=0, columnspan=2, sticky="nsew")
tr.Button(makine_ekrani, text="/", command=butonebolu, bg="#eee", **btn_params).grid(row=1, column=2, sticky="nsew")
tr.Button(makine_ekrani, text="*", command=butonecarpi, bg="#eee", **btn_params).grid(row=1, column=3, sticky="nsew")

tr.Button(makine_ekrani, text="7", command=buton7, **btn_params).grid(row=2, column=0, sticky="nsew")
tr.Button(makine_ekrani, text="8", command=buton8, **btn_params).grid(row=2, column=1, sticky="nsew")
tr.Button(makine_ekrani, text="9", command=buton9, **btn_params).grid(row=2, column=2, sticky="nsew")
tr.Button(makine_ekrani, text="-", command=butoneksi, bg="#eee", **btn_params).grid(row=2, column=3, sticky="nsew")

tr.Button(makine_ekrani, text="4", command=buton4, **btn_params).grid(row=3, column=0, sticky="nsew")
tr.Button(makine_ekrani, text="5", command=buton5, **btn_params).grid(row=3, column=1, sticky="nsew")
tr.Button(makine_ekrani, text="6", command=buton6, **btn_params).grid(row=3, column=2, sticky="nsew")
tr.Button(makine_ekrani, text="+", command=butonplus, bg="#eee", **btn_params).grid(row=3, column=3, sticky="nsew")

tr.Button(makine_ekrani, text="1", command=buton1, **btn_params).grid(row=4, column=0, sticky="nsew")
tr.Button(makine_ekrani, text="2", command=buton2, **btn_params).grid(row=4, column=1, sticky="nsew")
tr.Button(makine_ekrani, text="3", command=buton3, **btn_params).grid(row=4, column=2, sticky="nsew")
tr.Button(makine_ekrani, text="0", command=buton0, **btn_params).grid(row=4, column=3, sticky="nsew")

tr.Button(makine_ekrani, text="=", command=butoneit, bg="#4CAF50", fg="white", **btn_params).grid(row=5, column=0, columnspan=4, sticky="nsew")

form.mainloop()