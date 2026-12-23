# OpenCV Görüntü İşleme Workshop

İlim Yayma Cemiyeti & Alaca Teknoloji Takımı tarafından düzenlenen **İYC Tech Workshop — OpenCV ile Bilgisayarlı Görü Uygulamaları** eğitimi boyunca yaptığım ders çalışmalarını ve uygulamaları burada topladım.

Eğitmen: Ali Çetinkaya ([github.com/acetinkaya](https://github.com/acetinkaya))

## Kurulum

VS Code terminalde sanal ortamı açıp paketleri kurdum:

```powershell
uv venv
.\.venv\Scripts\activate
uv pip install numpy matplotlib pillow opencv-python opencv-contrib-python scikit-image ipykernel
uv pip install customtkinter ultralytics lap
```

Kurulumu test etmek için:

```powershell
python test_kurulum.py
```

## Kodların Açıklamaları

### Kurulum ve Temeller

- `test_kurulum.py` — Kütüphane sürümlerini yazdırıp (Windows UTF-8 uyumlu) siyah tuval üstüne test çizimi yapar.
- `d00_ilk-kurulum.py` ve `dersler/d00_ilk-kurulum.py` — İlk kurulum test kodu, sürümleri kontrol eder ve pencere açar.
- `d01_-1_goruntu_anatomisi.py` — Görseli okuyup boyut, genişlik, yükseklik ve kanal sayısını (`shape`) yazdırır. Dosya yoksa kendi test görselini çizer.
- `dersler/_3_Ders.py` — ROI ile belli bir bölgeyi seçip bulanıklaştırır, resmi 30 derece döndürür ve 2x dijital zoom yapar.
- `dersler/_4_Ders.py` — NumPy toplama taşması ile `cv2.add` arasındaki farkı gösterir, kamera/video üstüne şeffaflığı ayarlanabilen filigran ekler.
- `dersler/_5_Ders.py` — Canlı görüntüye Canny kenar tespiti uygulayıp video olarak `ciktilar/` klasörüne kaydeder.

### Histogram ve Kontrast

- `dersler/_6_Ders.py` — Gri görüntülerin histogramını çizer ve parlaklık/kontrasta göre karanlık, parlak, düşük kontrastlı veya normal diye yorumlar.
- `dersler/_7_Ders.py` — Kontrast germe, histogram eşitleme ve CLAHE yöntemlerini kıyaslar; renkli resimde BGR yerine LAB + CLAHE kullanmanın farkını gösterir.
- `dersler/_8_Ders.py` — Kamera veya videoda canlı histogram gösterir, klavyeyle (`o`, `g`, `e`, `c`) yöntem değiştirilebilir.

### Gürültü Temizleme ve Kenar Tespiti

- `dersler/_9_Ders.py` — Görüntüye Gauss ve tuz-biber gürültüsü ekleyip ortalama, Gauss ve medyan filtrelerini PSNR değerine göre karşılaştırır.
- `dersler/_10_ders.py` — Canlı görüntüde ortalama, Gauss, medyan ve bilateral filtreleri dener; FPS, fark görüntüsü ve Laplacian ile keskinlik ölçer.
- `dersler/_11_ders.py` — Canny öncesinde bulanıklaştırmanın etkisini, Sobel X/Y yönlü kenarları ve farklı Canny eşiklerini karşılaştırır.

### Eşikleme, Morfoloji ve Renk

- `dersler/_12_ders.py` — Sabit eşik, Otsu ve adaptif eşiklemeyi (`GAUSSIAN` / `MEAN`) 4'lü ekranda canlı karşılaştırır.
- `dersler/_13_Ders.py` — Aşınma, genişleme, açma ve kapama işlemlerinin maske üzerindeki parça ve delik sayısına etkisini gösterir.
- `dersler/_14_Ders.py` — HSV kaydırıcılarıyla renk maskesi çıkarır; `p` tuşuyla ekran ortasındaki rengi öğrenip `m` ile morfolojiyi açıp kapatır.

### Nesne Analizi, Takip ve Arayüz

- `dersler/_15_Ders.py` — Konturları bulup alan filtresi uygular; kutu çizimi, ağırlık merkezi ve en/boy oranını hesaplar.
- `dersler/_16_Ders.py` — Hareketli nesneleri ID vererek takip eder (`MerkezIzleyici`), arkalarında iz çizer ve çizgiyi geçenleri aşağı/yukarı diye sayar.
- `dersler/_17_Ders.py` — `customtkinter` ile yaptığımız masaüstü arayüzü. Video/kamera açma, eşik ve parlaklık ayarı, fareyle şerit çizme, ekran görüntüsü ve video kaydı içerir.
- `dersler/_18_Ders.py` — KVKK amaçlı yüz ve plaka adayı maskeleme uygulaması. Blur, mozaik ve düz kapatma seçenekleri var.

### Su Üstü Hedef Tespiti ve Otonom Sistem

- `dersler/_19_Ders.py` — Deniz sahnesinde su rengini öğrenip parlama ve ufuk üstünü temizleyerek renk, hareket (MOG2) ve ikisinin kesişimiyle hedef bulur.
- `dersler/_20_ders.py` — Bulunan hedefe göre yön komutu (`SOLA DON`, `SAGA DON`, `ILERI GIT`), tahmini hız/mesafe ve yasak bölge ihlal alarmı üretir; verileri `ciktilar/telemetri.json` dosyasına yazar.

### YOLOv8 ile Nesne Tespiti ve Trafik Analizi

- `dersler/_21_ders.py` — YOLOv8 ile kamera, resim veya video üzerinden canlı tespit yapar. Güven eşiği deneyi ve `yolov8n` / `yolov8s` hız karşılaştırması da var.
- `dersler/_22_ders.py` — YOLOv8 + ByteTrack kullanarak araçları takip eder, sol/sağ şeritteki anlık ve toplam araç sayısını hesaplayıp yoğunluk durumunu (`AKICI` / `ORTA` / `YOGUN`) gösterir. Sonuçları `ciktilar/trafik_analizi.json` dosyasına kaydeder.

### Kendi Birleşik Uygulamam

- `ust_gecit_analizi.py` — 16., 17. ve 18. derslerdeki takip/sayım, fareyle bölge (ROI) çizme ve plaka adayı blurlama kısımlarını üst geçit videosu için tek dosyada birleştirdim.

## Örnek Çıktılar

Ders 19'daki benzetim sahnesinde kesişim kipi çıktısı:

![Su üstü hedef tespiti](gorseller/19_ders_su_ustu_tespit.jpg)

Ders 22'deki YOLOv8s + ByteTrack kodunun trafik videosu üzerindeki çıktısı:

![YOLOv8 trafik analizi](gorseller/22_ders_trafik_analizi.jpg)

![Trafik analizi önizleme](gorseller/22_ders_trafik_demo.gif)

---

*Not: Ham videolar, indirilen `.pt` model dosyaları ve geçici `ciktilar/` klasörü boyut nedeniyle `.gitignore` içinde.*
*Ders 7 ve 8'de eski modül adı (`d03_01_histogram_analizi`) yazıyor, depoda o dosya `_6_Ders.py` olarak duruyor.*
