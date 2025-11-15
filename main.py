import tkinter as tk  # Bu satır, Tkinter kütüphanesini içe aktararak arayüz oluşturmayı sağlar.
import random  # Bu satır, topların rastgele yönlere hareket etmesini sağlamak için random kütüphanesini içe aktarır.
from PIL import Image, ImageTk  # Bu satır, Pillow kütüphanesini kullanarak PNG görüntülerini işlemek için gerekli modülleri içe aktarır.
from top import Top  # Bu satır, top oluşturma ve hareket ettirme işlemlerini yapan Top sınıfını içe aktarır.
from utils import BOYUTLAR  # Bu satır, top boyutlarının tutulduğu sözlüğü içe aktarır.


class AnimasyonluCizimEkrani:
    def __init__(self, root):
        # Bu satır sınıfın ana penceresini root olarak kaydeder.
        self.root = root

        # Bu satır uygulama penceresinin başlığını belirler.
        self.root.title("Ball Animation - Telefon Tasarımı")

        # ============================================================
        #            TELEFON PNG — PILLOW İLE YÜKLENİYOR
        # ============================================================

        # Bu satır telefon.png dosyasını Pillow ile açar.
        img = Image.open("telefon.png")

        # Bu satır, açılan PNG görüntüsünü Tkinter’da kullanılabilir hale getirir.
        self.telefon_resmi = ImageTk.PhotoImage(img)

        # Bu satır, telefon görselinin genişlik ve yüksekliğini değişkenlere kaydeder.
        img_w, img_h = img.size

        # Bu satır pencere genişliğini telefon resmine göre belirler.
        pencere_gen = img_w + 40

        # Bu satır pencere yüksekliğini telefon resmine göre belirler.
        pencere_yuk = img_h + 40

        # Bu satır pencerenin başlangıç boyutunu ayarlar.
        self.root.geometry(f"{pencere_gen}x{pencere_yuk}")

        # Bu satır pencerenin minimum boyutunun telefon resmi boyutundan küçük olmamasını sağlar.
        self.root.minsize(pencere_gen, pencere_yuk)

        # Bu satır pencerenin büyütülmesine izin verir.
        self.root.resizable(True, True)

        # ----------------------------------------------------------------
        #   TÜM ARAYÜZÜ TUTAN SABİT FRAME (pencere büyüse bile değişmez)
        # ----------------------------------------------------------------

        # Bu satır, tüm arayüz elemanlarını taşıyan sabit bir Frame oluşturur.
        self.ui = tk.Frame(self.root, width=pencere_gen, height=pencere_yuk)

        # Bu satır frame’in ortalanarak yerleştirilmesini sağlar.
        self.ui.pack(expand=True)

        # Bu satır frame’in içeriğe göre yeniden boyutlanmasını engeller.
        self.ui.pack_propagate(False)

        # Bu satır telefon PNG’sinin ekranda görünmesi için label oluşturur.
        self.telefon_label = tk.Label(self.ui, image=self.telefon_resmi, bd=0)

        # Bu satır telefon görselinin pencereye yerleştirilmesini sağlar.
        self.telefon_label.place(x=20, y=20)

        # ============================================================
        #                TELEFONUN BEYAZ EKRAN ALANI
        # ============================================================

        # Bu satır canvas’ın X koordinatını belirler.
        ekran_x = 69

        # Bu satır canvas’ın Y koordinatını belirler.
        ekran_y = 108

        # Bu satır canvas'ın genişliğini belirler.
        ekran_gen = 189

        # Bu satır canvas'ın yüksekliğini belirler.
        ekran_yuk = 240

        # Bu satır canvas (topların hareket ettiği alan) oluşturur.
        self.canvas = tk.Canvas(
            self.ui,
            bg="white",
            width=ekran_gen,
            height=ekran_yuk,
            highlightthickness=0
        )

        # Bu satır canvas’ın ekrana yerleştirilmesini sağlar.
        self.canvas.place(x=ekran_x, y=ekran_y)

        # ============================================================
        #              KALP TUŞU REFERANS NOKTASI
        # ============================================================

        # Bu satır kalp tuşunun X koordinatını hesaplar.
        kalp_x = 20 + img_w // 2

        # Bu satır kalp tuşunun Y koordinatını hesaplar.
        kalp_y = ekran_y + ekran_yuk + 15

        # ============================================================
        #        METAL YUVARLAK TUŞLAR (PILLOW İLE ŞEFFAF)
        # ============================================================

        # Bu fonksiyon, metal görünümünde yuvarlak bir buton oluşturur.
        def metal_tus(x, y, r, komut):

            # Bu satır metal tuşun çizileceği Canvas alanını oluşturur.
            tus = tk.Canvas(
                self.ui,
                width=r * 2 + 8,
                height=r * 2 + 8,
                highlightthickness=0,
                bd=0,
                bg=self.ui["bg"]  # arka planı şeffaf gösterir
            )

            # Bu satır metal tuşu istenen koordinatlara yerleştirir.
            tus.place(x=x - r, y=y - r)

            # Bu satır tuşun gölge efektini oluşturur.
            tus.create_oval(
                2, 2, r * 2 + 6, r * 2 + 6,
                fill="#8a8a8a",
                outline="#5a5a5a",
                width=2
            )

            # Bu satır metal yüzeyin parlak kısmını oluşturur.
            tus.create_oval(
                4, 4, r * 2 + 2, r * 2 + 2,
                fill="#dcdcdc",
                outline="#ffffff",
                width=1
            )

            # Bu satır tıklanabilir asıl yuvarlak butonu oluşturur.
            btn = tus.create_oval(
                6, 6, r * 2, r * 2,
                fill="#c0c0c0",
                outline="#e8e8e8",
                width=1
            )

            # Bu satır tuşa tıklanınca ilgili komutun çalışmasını sağlar.
            tus.tag_bind(btn, "<Button-1>", lambda e: komut())

        # Bu satırlar küçük, orta ve büyük top için üç metal buton oluşturur.
        metal_tus(kalp_x - 50, kalp_y + 85, 10,  lambda: self.boyut_sec(BOYUTLAR["küçük"]))
        metal_tus(kalp_x - 5,  kalp_y + 85, 12, lambda: self.boyut_sec(BOYUTLAR["orta"]))
        metal_tus(kalp_x + 40, kalp_y + 85, 14, lambda: self.boyut_sec(BOYUTLAR["büyük"]))

        # ============================================================
        #               RENK TUŞLARI (KARE – GERÇEK TUŞ)
        # ============================================================

        # Bu satır kare tuşların genişliğini belirler.
        kare = 35

        # Bu satır kareler arası boşluk miktarını belirler.
        bos = 10

        # Bu satır renk tuşlarının Y koordinatını belirler.
        renk_y = kalp_y + 120

        # Bu satır renk tuşlarının X başlangıç noktasını belirler.
        renk_x_bas = kalp_x - 60

        # Bu fonksiyon bir adet renk butonu oluşturur.
        def renk_buton(renk, index):

            # Bu satır butonun X konumunu hesaplar.
            x = renk_x_bas + index * (kare + bos)

            # Bu satır renk butonunu oluşturur.
            tk.Button(
                self.ui,
                bg=renk,
                bd=2,
                activebackground=renk,
                relief="raised",
                command=lambda c=renk: self.renk_sec(c)
            ).place(x=x, y=renk_y, width=kare, height=kare)

        # Bu satırlar pembe, mavi ve sarı renk butonlarını oluşturur.
        renk_buton("#F28BBE", 0)
        renk_buton("#76B7FF", 1)
        renk_buton("#F7E96D", 2)

        # ============================================================
        #     KALP TUŞUNUN SAĞI VE SOLUNDAKİ START–STOP–RESET–SPEED
        # ============================================================

        # Bu satır büyük fonksiyon butonlarının genişliğini belirler.
        buton_gen = 55

        # Bu satır buton grubunun Y pozisyonunu belirler.
        buton_y = kalp_y - 8

        # Bu satır START butonunu oluşturur.
        tk.Button(self.ui, text="START", command=self.start).place(
            x=kalp_x - 100, y=buton_y + 22, width=buton_gen, height=25)

        # Bu satır STOP butonunu oluşturur.
        tk.Button(self.ui, text="STOP", command=self.stop).place(
            x=kalp_x - 100, y=buton_y + 52, width=buton_gen, height=25)

        # Bu satır RESET butonunu oluşturur.
        tk.Button(self.ui, text="RESET", command=self.reset).place(
            x=kalp_x + 48, y=buton_y + 22, width=buton_gen, height=25)

        # Bu satır Speed Up butonunu oluşturur.
        tk.Button(self.ui, text="Speed up", command=self.speed_up).place(
            x=kalp_x + 48, y=buton_y + 52, width=buton_gen, height=25)

        # ============================================================
        #                PROGRAM DEĞİŞKENLERİ
        # ============================================================

        # Bu satır mevcut topları saklamak için boş bir liste oluşturur.
        self.toplar = []

        # Bu satır animasyonun açık olup olmadığını kontrol eder.
        self.animasyon_aktif = False

        # Bu satır seçilen boyut bilgisini tutar.
        self.secilen_boyut = None

        # Bu satır seçilen renk bilgisini tutar.
        self.secilen_renk = None

        # Bu satır animasyon fonksiyonunun 20 ms sonra çalışmasını planlar.
        self.root.after(20, self.animasyon)

    # ============================================================
    #          SEÇİMLER & ANİMASYON
    # ============================================================

    def boyut_sec(self, yaricap):
        # Bu satır seçilen top boyutunu kaydeder.
        self.secilen_boyut = yaricap

        # Bu satır top oluşturma sürecini tetikler.
        self.top_olustur()

    def renk_sec(self, renk):
        # Bu satır seçilen rengi kaydeder.
        self.secilen_renk = renk

        # Bu satır top oluşturmayı tetikler.
        self.top_olustur()

    def top_olustur(self):
        # Bu satır, hem boyut hem renk seçilmeden top oluşturmayı engeller.
        if self.secilen_boyut and self.secilen_renk:

            # Bu satır yeni bir top nesnesi oluşturur.
            top = Top(self.canvas, self.secilen_renk, self.secilen_boyut)

            # Bu satır oluşturulan topu listeye ekler.
            self.toplar.append(top)

            # Bu satır animasyon açıksa topa hareket yönü verir.
            if self.animasyon_aktif:

                # Bu satır topa rastgele sağ/sol yönünde başlangıç hızı verir.
                top.dx = random.choice([-1, 1]) * top.hiz

                # Bu satır topa rastgele yukarı/aşağı yönünde başlangıç hızı verir.
                top.dy = random.choice([-1, 1]) * top.hiz

            # Bu satır renk seçim değişkenini sıfırlar.
            self.secilen_renk = None

            # Bu satır boyut seçim değişkenini sıfırlar.
            self.secilen_boyut = None

    def animasyon(self):
        # Bu satır animasyon aktifse topları hareket ettirir.
        if self.animasyon_aktif:

            # Bu satır tüm topları döngüyle kontrol eder.
            for t in self.toplar:

                # Bu satır topun hareket fonksiyonunu çağırır.
                t.hareket_et()

        # Bu satır animasyon fonksiyonunun kendisini tekrar çağırmasını sağlar.
        self.root.after(20, self.animasyon)

    def start(self):
        # Bu satır animasyonu aktif hale getirir.
        self.animasyon_aktif = True

        # Bu satır tüm topları kontrol eder.
        for t in self.toplar:

            # Bu satır eğer top hareketsizse ona başlangıç hızı verir.
            if t.dx == 0 and t.dy == 0:
                t.dx = random.choice([-1, 1]) * t.hiz
                t.dy = random.choice([-1, 1]) * t.hiz

    def stop(self):
        # Bu satır animasyonu durdurur.
        self.animasyon_aktif = False

    def reset(self):
        # Bu satır animasyonu durdurur.
        self.animasyon_aktif = False

        # Bu satır tüm topları canvas üzerinden siler.
        for t in self.toplar:
            self.canvas.delete(t.id)

        # Bu satır toplar listesini tamamen temizler.
        self.toplar.clear()

    def speed_up(self):
        # Bu satır listedeki tüm topları döngüye sokar.
        for t in self.toplar:

            # Bu satır topun hızını artırır.
            t.hiz_arttir()


if __name__ == "__main__":
    # Bu satır Tkinter ana penceresini oluşturur.
    root = tk.Tk()

    # Bu satır animasyon ekranı sınıfını başlatır.
    app = AnimasyonluCizimEkrani(root)

    # Bu satır Tkinter'ın sürekli çalışan döngüsünü başlatır.
    root.mainloop()
