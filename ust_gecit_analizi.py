import os
import time
import cv2
import numpy as np

# ==============================================================================
# ÜST GEÇİT TRAFİK ANALİZİ
# (16. Ders Takip/Sayım + 17. Ders Bölge/ROI + 18. Ders Plaka Tespit/Blurlama)
# ==============================================================================

# Telefonla çektiğin videonun yolunu buraya yazabilirsin.
# Boş bırakırsan program açılışta dosya seçme penceresi açar.
VIDEO_YOLU = ""

PENCERE = "Ust Gecit Analizi"

# Araç boyutu ayarları (videodaki araç büyüklüğüne göre değiştirebilirsin)
ASGARI_ARAC_ALANI = 1800   # Bundan küçük hareketler gürültü sayılır
BUYUK_ARAC_ALANI = 12000   # Bundan büyükler Kamyon / Otobüs sayılır


# ------------------------------------------------------------------------------
# 1. TAKİP VE ÇİZGİ SAYACI (16. Dersten uyarlandı)
# ------------------------------------------------------------------------------
class MerkezIzleyici:
    def __init__(self, sabir=15, azami_mesafe=90):
        self.sabir = sabir
        self.azami_mesafe = azami_mesafe
        self.sonraki_id = 0
        self.merkezler = {}
        self.kutular = {}
        self.kayip = {}

    @staticmethod
    def _merkez_hesapla(kutu):
        x, y, w, h = kutu
        return (x + w // 2, y + h // 2)

    def _ekle(self, kutu):
        nesne_id = self.sonraki_id
        self.merkezler[nesne_id] = self._merkez_hesapla(kutu)
        self.kutular[nesne_id] = kutu
        self.kayip[nesne_id] = 0
        self.sonraki_id += 1
        return nesne_id

    def _sil(self, nesne_id):
        del self.merkezler[nesne_id]
        del self.kutular[nesne_id]
        del self.kayip[nesne_id]

    def _kayip_artir(self, nesne_id):
        self.kayip[nesne_id] += 1
        if self.kayip[nesne_id] > self.sabir:
            self._sil(nesne_id)

    def guncelle(self, kutular):
        gorulen = {}
        if len(kutular) == 0:
            for nesne_id in list(self.kayip):
                self._kayip_artir(nesne_id)
            return gorulen

        yeni_merkezler = [self._merkez_hesapla(k) for k in kutular]
        if len(self.merkezler) == 0:
            for kutu in kutular:
                gorulen[self._ekle(kutu)] = kutu
            return gorulen

        kimlikler = list(self.merkezler)
        eski = np.array([self.merkezler[i] for i in kimlikler], dtype=float)
        yeni = np.array(yeni_merkezler, dtype=float)
        D = np.linalg.norm(eski[:, None, :] - yeni[None, :, :], axis=2)

        kullanilan_eski, kullanilan_yeni = set(), set()
        for d in np.argsort(D, axis=None):
            i, j = np.unravel_index(d, D.shape)
            if D[i, j] > self.azami_mesafe:
                break
            if i in kullanilan_eski or j in kullanilan_yeni:
                continue
            nesne_id = kimlikler[i]
            self.merkezler[nesne_id] = yeni_merkezler[j]
            self.kutular[nesne_id] = kutular[j]
            self.kayip[nesne_id] = 0
            gorulen[nesne_id] = kutular[j]
            kullanilan_eski.add(i)
            kullanilan_yeni.add(j)

        for i, nesne_id in enumerate(kimlikler):
            if i not in kullanilan_eski:
                self._kayip_artir(nesne_id)

        for j, kutu in enumerate(kutular):
            if j not in kullanilan_yeni:
                gorulen[self._ekle(kutu)] = kutu

        return gorulen


class CizgiSayaci:
    def __init__(self, cizgi_y=320):
        self.cizgi_y = cizgi_y
        self.asagi = 0
        self.yukari = 0
        self.onceki_y = {}
        self.sayilanlar = set()

    def guncelle(self, izleyici):
        for nesne_id, (cx, cy) in izleyici.merkezler.items():
            if nesne_id in self.onceki_y and nesne_id not in self.sayilanlar:
                py = self.onceki_y[nesne_id]
                if py < self.cizgi_y <= cy:
                    self.asagi += 1
                    self.sayilanlar.add(nesne_id)
                elif py >= self.cizgi_y > cy:
                    self.yukari += 1
                    self.sayilanlar.add(nesne_id)
            self.onceki_y[nesne_id] = cy

        for nesne_id in list(self.onceki_y):
            if nesne_id not in izleyici.merkezler:
                del self.onceki_y[nesne_id]
                self.sayilanlar.discard(nesne_id)

        return self.asagi, self.yukari


# ------------------------------------------------------------------------------
# 2. BÖLGE (ROI) YARDIMCILARI (17. Dersten uyarlandı)
# ------------------------------------------------------------------------------
def nokta_icinde(nokta, poligon):
    if not poligon or len(poligon) < 3:
        return False
    poli = np.array(poligon, dtype=np.int32)
    return cv2.pointPolygonTest(poli, (float(nokta[0]), float(nokta[1])), False) >= 0


# ------------------------------------------------------------------------------
# 3. PLAKA ADAYI BULMA VE BLURLAMA (18. Dersten uyarlandı)
# ------------------------------------------------------------------------------
def _cakisanlari_ele(kutular, esik=0.6):
    kutular = sorted(kutular, key=lambda k: k[2] * k[3], reverse=True)
    kalan = []
    for (x, y, w, h) in kutular:
        ayni = False
        for (X, Y, W, H) in kalan:
            ix = max(0, min(x + w, X + W) - max(x, X))
            iy = max(0, min(y + h, Y + H) - max(y, Y))
            if ix * iy >= esik * w * h:
                ayni = True
                break
        if not ayni:
            kalan.append((x, y, w, h))
    return kalan


def plaka_adaylari_bul(kare, en_boy_alt=2.0, en_boy_ust=6.0,
                       asgari_alan=350, azami_alan=20000):
    gri = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)
    gri = cv2.bilateralFilter(gri, 11, 17, 17)
    kenar = cv2.Canny(gri, 40, 200)

    cekirdek = cv2.getStructuringElement(cv2.MORPH_RECT, (19, 5))
    kapali = cv2.morphologyEx(kenar, cv2.MORPH_CLOSE, cekirdek)

    konturlar, _ = cv2.findContours(kapali, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    adaylar = []
    for kontur in konturlar:
        alan = cv2.contourArea(kontur)
        if not (asgari_alan < alan < azami_alan):
            continue
        x, y, w, h = cv2.boundingRect(kontur)
        if h == 0:
            continue
        oran = w / h
        if not (en_boy_alt <= oran <= en_boy_ust):
            continue
        if alan / (w * h) < 0.35:
            continue
        adaylar.append((x, y, w, h))

    return _cakisanlari_ele(adaylar)


def bulaniklastir(kare, kutu, siddet=0.6):
    x, y, w, h = [int(v) for v in kutu]
    H, W = kare.shape[:2]
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    roi = kare[y0:y1, x0:x1]
    k = max(3, int(min(x1 - x0, y1 - y0) * siddet))
    k = k if k % 2 == 1 else k + 1
    kare[y0:y1, x0:x1] = cv2.GaussianBlur(roi, (k, k), 0)


# ------------------------------------------------------------------------------
# 4. VİDEO SEÇİMİ VE YEDEK TEST SAHNESİ
# ------------------------------------------------------------------------------
def video_sec():
    try:
        import tkinter as tk
        from tkinter import filedialog
        kok = tk.Tk()
        kok.withdraw()
        kok.attributes("-topmost", True)
        yol = filedialog.askopenfilename(
            title="Üst geçit videosunu seçin",
            filetypes=[("Video", "*.mp4 *.avi *.mov *.mkv"), ("Tümü", "*.*")],
        )
        kok.destroy()
        return yol
    except Exception:
        return ""


def ornek_trafik_kare(kare_no, genislik=960, yukseklik=540):
    """Video seçilmezse test amaçlı yapay üst geçit sahnesi üretir."""
    g = np.full((yukseklik, genislik, 3), 45, dtype=np.uint8)
    cv2.rectangle(g, (160, 0), (460, yukseklik), (65, 65, 65), -1)
    cv2.rectangle(g, (500, 0), (800, yukseklik), (65, 65, 65), -1)
    for y in range(0, yukseklik, 50):
        cv2.line(g, (310, y), (310, y + 25), (190, 190, 190), 2)
        cv2.line(g, (650, y), (650, y + 25), (190, 190, 190), 2)

    araclar = [
        (210, (kare_no * 5) % (yukseklik + 160) - 80, 95, 130, (80, 160, 230)),
        (555, yukseklik - ((kare_no * 6 + 120) % (yukseklik + 160)) + 40, 100, 140, (90, 210, 120)),
    ]
    for x, y, w, h, renk in araclar:
        cv2.rectangle(g, (x, y), (x + w, y + h), renk, -1)
        cv2.rectangle(g, (x + 18, y + h - 22), (x + w - 18, y + h - 6), (240, 240, 240), -1)
        cv2.putText(g, "34ABC12", (x + 21, y + h - 9),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.36, (20, 20, 20), 1)
    return g


# ------------------------------------------------------------------------------
# 5. ANA PROGRAM
# ------------------------------------------------------------------------------
def calistir():
    yol = VIDEO_YOLU
    if not yol or not os.path.exists(yol):
        yol = video_sec()

    yapay_mod = False
    kap = None
    if yol and os.path.exists(yol):
        kap = cv2.VideoCapture(yol)
        if not kap.isOpened():
            print("[!] Video açılamadı, yapay test sahnesi açılıyor...")
            yapay_mod = True
    else:
        print("[i] Video seçilmedi, yapay test sahnesi açılıyor...")
        yapay_mod = True

    arka_plan = cv2.createBackgroundSubtractorMOG2(
        history=500, varThreshold=45, detectShadows=True
    )
    cekirdek = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))

    izleyici = MerkezIzleyici(sabir=15, azami_mesafe=100)
    sayac = CizgiSayaci(cizgi_y=320)

    # Etkileşimli durumlar
    roi_yesil, roi_kirmizi = [], []
    aktif_cizim = None          # "yesil" veya "kirmizi"
    gecici_noktalar = []
    plaka_bul_acik = True
    plaka_blurla = False
    duraklat = False
    kaydedici = None
    kare_no = 0
    son_kare = None

    def fare_olayi(event, x, y, flags, param):
        nonlocal aktif_cizim, gecici_noktalar, roi_yesil, roi_kirmizi
        if aktif_cizim is None:
            return
        if event == cv2.EVENT_LBUTTONDOWN:
            gecici_noktalar.append((x, y))
        elif event == cv2.EVENT_RBUTTONDOWN and len(gecici_noktalar) >= 3:
            if aktif_cizim == "yesil":
                roi_yesil = gecici_noktalar.copy()
            else:
                roi_kirmizi = gecici_noktalar.copy()
            gecici_noktalar = []
            aktif_cizim = None

    cv2.namedWindow(PENCERE)
    cv2.setMouseCallback(PENCERE, fare_olayi)

    print("""
    ==========================================================
     ÜST GEÇİT TRAFİK ANALİZİ - KONTROLLER
    ----------------------------------------------------------
       1       : Yeşil Bölge çiz (sol tık nokta, sağ tık bitir)
       2       : Kırmızı Bölge çiz (sol tık nokta, sağ tık bitir)
       c       : Çizilen bölgeleri temizle
       w / s   : Sayım çizgisini yukarı / aşağı taşı
       p       : Plaka tespiti aç / kapa
       b       : Plaka blurlama (KVKK) aç / kapa
       Bosluk  : Duraklat / Devam et
       k       : Ekran görüntüsü kaydet (ciktilar/)
       r       : Video kaydını başlat / durdur (ciktilar/)
       q       : Çıkış
    ==========================================================
    """)

    while True:
        if not duraklat or son_kare is None:
            if yapay_mod:
                kare = ornek_trafik_kare(kare_no)
            else:
                ok, kare = kap.read()
                if not ok:
                    kap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                    continue
                # Ekrana sığacak şekilde 960px genişliğe ölçekle
                h_orj, w_orj = kare.shape[:2]
                if w_orj > 960:
                    olcek = 960.0 / w_orj
                    kare = cv2.resize(kare, (960, int(h_orj * olcek)))
            son_kare = kare.copy()
            kare_no += 1

        kare = son_kare.copy()
        H, W = kare.shape[:2]
        sayac.cizgi_y = max(40, min(H - 40, sayac.cizgi_y))

        # --- A) Hareketli Araç Tespiti (MOG2 + Morfoloji + Kontur) ---
        fg = arka_plan.apply(kare)
        _, maske = cv2.threshold(fg, 200, 255, cv2.THRESH_BINARY)
        maske = cv2.morphologyEx(maske, cv2.MORPH_OPEN, cekirdek)
        maske = cv2.morphologyEx(maske, cv2.MORPH_CLOSE, cekirdek, iterations=2)

        konturlar, _ = cv2.findContours(maske, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        arac_kutulari = []
        buyuk_arac = 0
        for kontur in konturlar:
            alan = cv2.contourArea(kontur)
            if alan < ASGARI_ARAC_ALANI:
                continue
            x, y, w, h = cv2.boundingRect(kontur)
            arac_kutulari.append((x, y, w, h))
            if alan >= BUYUK_ARAC_ALANI:
                buyuk_arac += 1

        # --- B) Takip ve Yönlü Sayım (16. Ders) ---
        gorulen = izleyici.guncelle(arac_kutulari)
        asagi, yukari = sayac.guncelle(izleyici)

        # --- C) Bölge Sayımı (17. Ders) ---
        yesil_icinde = 0
        kirmizi_icinde = 0

        for nesne_id, (x, y, w, h) in gorulen.items():
            cx, cy = x + w // 2, y + h // 2
            renk = (0, 255, 255)
            if nokta_icinde((cx, cy), roi_yesil):
                yesil_icinde += 1
                renk = (0, 255, 0)
            elif nokta_icinde((cx, cy), roi_kirmizi):
                kirmizi_icinde += 1
                renk = (0, 0, 255)

            tip = "Buyuk" if (w * h) >= BUYUK_ARAC_ALANI * 1.4 else "Arac"
            cv2.rectangle(kare, (x, y), (x + w, y + h), renk, 2)
            cv2.circle(kare, (cx, cy), 4, renk, -1)
            cv2.putText(kare, f"#{nesne_id} {tip}", (x, max(20, y - 6)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, renk, 2)

        # --- D) Plaka Adayı Bulma / Blurlama (18. Ders) ---
        plaka_sayisi = 0
        if plaka_bul_acik:
            plakalar = plaka_adaylari_bul(kare)
            plaka_sayisi = len(plakalar)
            for kutu in plakalar:
                if plaka_blurla:
                    bulaniklastir(kare, kutu)
                x, y, w, h = kutu
                cv2.rectangle(kare, (x, y), (x + w, y + h), (255, 180, 0), 2)
                cv2.putText(kare, "PLAKA?", (x, max(20, y - 5)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 180, 0), 2)

        # --- E) Çizim ve Bilgi Paneli ---
        cv2.line(kare, (0, sayac.cizgi_y), (W, sayac.cizgi_y), (0, 200, 255), 2)

        for poli, renk in [(roi_yesil, (0, 255, 0)), (roi_kirmizi, (0, 0, 255))]:
            if len(poli) >= 3:
                cv2.polylines(kare, [np.array(poli, dtype=np.int32)], True, renk, 2)
        if len(gecici_noktalar) >= 2:
            cv2.polylines(kare, [np.array(gecici_noktalar, dtype=np.int32)], False, (255, 255, 255), 2)
        for p in gecici_noktalar:
            cv2.circle(kare, p, 4, (0, 255, 255), -1)

        cv2.rectangle(kare, (0, 0), (W, 56), (20, 20, 20), -1)
        ust_yazi = (
            f"TOPLAM: {asagi + yukari}  (Asagi: {asagi} | Yukari: {yukari})   "
            f"Anlik Arac: {len(gorulen)}   Plaka Adayi: {plaka_sayisi}"
        )
        alt_yazi = (
            f"Yesil Bolge: {yesil_icinde} | Kirmizi Bolge: {kirmizi_icinde}   "
            f"| Plaka Blur (b): {'ACIK' if plaka_blurla else 'KAPALI'}"
        )
        if aktif_cizim:
            alt_yazi = f"CIZIM MODU ({aktif_cizim.upper()}): Sol tikla nokta ekle, sag tikla bitir."

        cv2.putText(kare, ust_yazi, (12, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.58, (0, 255, 255), 2)
        cv2.putText(kare, alt_yazi, (12, 46), cv2.FONT_HERSHEY_SIMPLEX, 0.48, (200, 255, 200), 1)

        if kaydedici is not None:
            kaydedici.write(kare)
            cv2.circle(kare, (W - 24, 28), 8, (0, 0, 255), -1)

        cv2.imshow(PENCERE, kare)

        tus = cv2.waitKey(25 if yapay_mod else 1) & 0xFF
        if tus == ord("q") or cv2.getWindowProperty(PENCERE, cv2.WND_PROP_VISIBLE) < 1:
            break
        elif tus == ord(" "):
            duraklat = not duraklat
        elif tus == ord("1"):
            aktif_cizim = "yesil"
            gecici_noktalar = []
        elif tus == ord("2"):
            aktif_cizim = "kirmizi"
            gecici_noktalar = []
        elif tus == ord("c"):
            roi_yesil, roi_kirmizi, gecici_noktalar = [], [], []
            aktif_cizim = None
        elif tus == ord("w"):
            sayac.cizgi_y -= 15
        elif tus == ord("s"):
            sayac.cizgi_y += 15
        elif tus == ord("p"):
            plaka_bul_acik = not plaka_bul_acik
        elif tus == ord("b"):
            plaka_blurla = not plaka_blurla
        elif tus == ord("k"):
            os.makedirs("ciktilar", exist_ok=True)
            ad = f"ciktilar/ust_gecit_{int(time.time())}.png"
            cv2.imwrite(ad, kare)
            print(f"[✓] Kare kaydedildi: {ad}")
        elif tus == ord("r"):
            if kaydedici is None:
                os.makedirs("ciktilar", exist_ok=True)
                ad = f"ciktilar/ust_gecit_{int(time.time())}.mp4"
                kaydedici = cv2.VideoWriter(ad, cv2.VideoWriter_fourcc(*"mp4v"), 25.0, (W, H))
                print(f"[●] Video kaydı başladı: {ad}")
            else:
                kaydedici.release()
                kaydedici = None
                print("[■] Video kaydı durduruldu.")

    if kap is not None:
        kap.release()
    if kaydedici is not None:
        kaydedici.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    calistir()
