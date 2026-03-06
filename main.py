# 3
def fasl_aniqla(oy):
    oy = oy.lower()  # Katta-kichik harflarni farqlamaslik uchun
    bahor = ["mart", "aprel", "may"]
    yoz = ["iyun", "iyul", "avgust"]
    kuz = ["sentabr", "oktabr", "noyabr"]
    qish = ["dekabr", "yanvar", "fevral"]

    if oy in bahor:
        return "Bahor"
    elif oy in yoz:
        return "Yoz"
    elif oy in kuz:
        return "Kuz"
    elif oy in qish:
        return "Qish"
    else:
        return "Xato: noto‘g‘ri oy nomi"

oy_input = input("Oy: ")
print("Natija:", fasl_aniqla(oy_input))

# 4
def parol_tekshir(parol):
    xatolar = []

    if len(parol) < 8:
        xatolar.append("Parol uzunligi 8 belgidan kam")

    if not any(char.isdigit() for char in parol):
        xatolar.append("Parolda kamida 1 raqam bo‘lishi kerak")

    if xatolar:
        for xato in xatolar:
            print(xato)
    else:
        print("Parol qabul qilindi")

parol_input = input("Parol: ")
parol_tekshir(parol_input)

# 5
def transport_narxi(masofa, transport_turi):
    if masofa < 0:
        print("Masofa manfiy bo‘lishi mumkin emas")
        return

    if transport_turi == "taksi":
        narx = 5000 + 2000 * masofa
    elif transport_turi == "avtobus":
        narx = 3000 * masofa
    elif transport_turi == "poezd":
        narx = 10000 + 1500 * masofa
    else:
        print("Noto‘g‘ri transport turi kiritildi")
        return

    print("Narx:", int(narx), "so‘m")


masofa = float(input("Masofa (km): "))
transport_turi = input("Transport: ")
transport_narxi(masofa, transport_turi)
# 6
def ball(a):
    if 90 <= a <= 100:
        print("alo")
    elif 70 <= a <= 89:
        print("Yaxshi")
    elif 50 <= a <= 69:
        print("qoniqarli")
    else:
        print("Qoniqarsiz")
ball(3)
# 7
def son_turi(son):
    if son > 0:
        print("Musbat")
    elif son < 0:
        print("Manfiy son")
    else:
        print("Nol")

a = son_turi(4)


# 8
def yosh_tekshir(yosh):
    if yosh < 0:
        print("Yosh manfiy bo‘lishi mumkin emas")
    elif yosh >= 18:
        print("Kirishga ruxsat")
    else:
        print("Kirish taqiqlanadi")

yosh_tekshir(18)
# 9. Email tekshiruvchisi
def email_tekshir(email):
    if "@" in email and "." in email:
        print("Email to‘g‘ri")
    else:
        print("Email noto‘g‘ri")

email_tekshir("ljhsgjh@.")
# 10. Chegirma hisoblash
def chegirma_hisobla(narx):
    if narx < 0:
        print("Narx manfiy bo‘lishi mumkin emas")
        return
    if narx > 100000:
        narx = narx * 0.9  # 10% chegirma
    elif 50000 <= narx <= 100000:
        narx = narx * 0.95  # 5% chegirma
    # 50000 dan kichik bo‘lsa narx o‘zgarmaydi
    print("Chegirmadan keyingi narx:", int(narx))
chegirma_hisobla(8400000)
