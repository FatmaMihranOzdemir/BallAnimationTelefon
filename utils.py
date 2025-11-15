# Bu satır, BOYUTLAR adlı sözlüğü oluşturur ve programda kullanılacak
# topların yarıçap değerlerini piksel cinsinden tanımlar.
# main.py içindeki boyut seçici tuşlar, bu sözlükten yarıçap değerlerini alır.

BOYUTLAR = {
    "küçük": 25,   # Bu satır küçük boyutlu topun yarıçapını 25 piksel olarak ayarlar.
    "orta": 38,    # Bu satır orta boyutlu topun yarıçapını 38 piksel olarak belirler.
    "büyük": 59    # Bu satır büyük boyutlu topun yarıçapını 59 piksel olarak tanımlar.
}

# NOT:
# Daha önce burada RENKLER sözlüğü bulunuyordu, ancak yeni tasarımında
# renkler doğrudan main.py içerisindeki renk seçme butonları tarafından belirleniyor.
# Bu nedenle RENKLER sözlüğü artık kullanılmıyor ve koddan kaldırıldı.
