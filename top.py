import random  # Bu satır, topların rastgele başlangıç konumu ve yön belirlemesi için random kütüphanesini içe aktarır. 


class Top:
    def __init__(self, canvas, renk, yaricap, hiz=3):
        # Bu satır topun çizileceği canvas nesnesini sınıf içinde saklar.
        self.canvas = canvas

        # Bu satır topun rengini (pembe, mavi, sarı vb.) kaydeder.
        self.renk = renk

        # Bu satır topun yarıçapını (küçük/orta/büyük) bir değişkende tutar.
        self.yaricap = yaricap

        # Bu satır topun temel hız değerini belirler (varsayılan 3).
        self.hiz = hiz

        # ------------------------------------------------------------
        #       TOPUN CANVAS İÇİNDEKİ BAŞLANGIÇ KONUMU AYARLANIYOR
        # ------------------------------------------------------------

        # Bu satır, canvas’ın güncel boyutlarının okunabilmesi için
        # Tkinter'ın bekleyen işlemlerini tamamlar.
        self.canvas.update_idletasks()

        # Bu satır, canvas genişliğini alır. Eğer width çok küçükse minimum değeri 100 yapar.
        w = max(100, self.canvas.winfo_width())

        # Bu satır, canvas yüksekliğini alır. Eğer height çok küçükse minimum değeri 100 yapar.
        h = max(100, self.canvas.winfo_height())

        # Bu satır, topun canvas içinde rastgele bir X konumu almasını sağlar.
        # Yarıçap kadar içeriden başlatılır ki top sınır dışında başlamasın.
        self.x = random.randint(yaricap, w - yaricap)

        # Bu satır, topa rastgele bir Y başlangıç konumu verir ve sınır dışına çıkmasını önler.
        self.y = random.randint(yaricap, h - yaricap)

        # ------------------------------------------------------------
        #                 TOPUN GÖRSEL ÇİZİMİNİ OLUŞTURUYORUZ
        # ------------------------------------------------------------

        # Bu satır canvas üzerinde bir daire (oval) oluşturur ve bu daire topun görsel temsili olur.
        # Çemberin koordinatları topun merkezine göre hesaplanır.
        self.id = self.canvas.create_oval(
            self.x - yaricap, self.y - yaricap,  # Sol üst köşe
            self.x + yaricap, self.y + yaricap,  # Sağ alt köşe
            fill=self.renk,                      # Topun rengi
            outline="black",                     # Topun dış çizgi rengi
            width=1                              # Topun kenar çizgi kalınlığı
        )

        # Bu satır topun yatay eksendeki (sağ-sol) hızını başlangıçta sıfır yapar.
        self.dx = 0

        # Bu satır topun dikey eksendeki (yukarı-aşağı) hızını başlangıçta sıfır yapar.
        self.dy = 0

    # ------------------------------------------------------------
    #                  TOPUN HAREKET ETTİĞİ FONKSİYON
    # ------------------------------------------------------------
    def hareket_et(self):
        # Bu satır topu dx (x yönü) ve dy (y yönü) kadar hareket ettirir.
        self.canvas.move(self.id, self.dx, self.dy)

        # Bu satır topun güncel koordinatlarını alır (x1, y1 sol üst – x2, y2 sağ alt).
        x1, y1, x2, y2 = self.canvas.coords(self.id)

        # Bu satır canvas’ın genişliğini okur.
        w = self.canvas.winfo_width()

        # Bu satır canvas’ın yüksekliğini okur.
        h = self.canvas.winfo_height()

        # ---------- KENARLARA ÇARPMA KONTROLÜ (X ekseni) ----------
        # Bu satır topun sol duvara (x1 <= 0) veya sağ duvara (x2 >= w) çarpıp çarpmadığını kontrol eder.
        if x1 <= 0 or x2 >= w:
            # Bu satır çarpma olduğunda topun x yönünü tersine çevirir (sağ → sol veya sol → sağ).
            self.dx = -self.dx

        # ---------- KENARLARA ÇARPMA KONTROLÜ (Y ekseni) ----------
        # Bu satır topun üst duvara (y1 <= 0) veya alt duvara (y2 >= h) çarpıp çarpmadığını kontrol eder.
        if y1 <= 0 or y2 >= h:
            # Bu satır çarpma olduğunda topun y yönünü tersine çevirir (yukarı ↔ aşağı).
            self.dy = -self.dy

    # ------------------------------------------------------------
    #                TOPUN HIZINI ARTIRAN FONKSİYON
    # ------------------------------------------------------------
    def hiz_arttir(self):
        # Bu satır topun x yönündeki hızının pozitif olup olmadığını kontrol eder.
        if self.dx > 0:
            # Bu satır pozitif hız varsa +1 artırır (top daha hızlı sağa gider).
            self.dx += 1
        elif self.dx < 0:
            # Bu satır negatif hız varsa -1 azaltır (top daha hızlı sola gider).
            self.dx -= 1

        # Bu satır topun y yönündeki hızının pozitif olup olmadığını kontrol eder.
        if self.dy > 0:
            # Bu satır pozitif y hızı varsa +1 artırır (aşağı hareket hızlanır).
            self.dy += 1
        elif self.dy < 0:
            # Bu satır negatifse -1 azaltılır (yukarı hareket hızlanır).
            self.dy -= 1

        # Bu satır topun genel hız değerini de artırır (gelecekteki hareketlere referans olur).
        self.hiz += 1
