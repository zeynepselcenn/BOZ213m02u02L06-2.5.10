word = input("Bulmak istediğiniz sözcüğü girin: ").upper()
strn = input("Aramak istediğiniz stringi girin: ").upper()

bulundu = True
start = 0

for harf in word:
    pos = strn.find(harf, start)

    if pos == -1:
        bulundu = False
        break

    start = pos + 1

if bulundu:
    print("Evet")
else:
    print("Hayır")
