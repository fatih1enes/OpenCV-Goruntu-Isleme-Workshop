# OpenCV ile Görüntü İşleme Workshop

İlim Yayma Cemiyeti & Alaca Teknoloji Takımı iş birliğiyle düzenlenen **İYC Tech Workshop Series — OpenCV ile Bilgisayarlı Görü Uygulamaları** kapsamında geliştirilen çalışmalar, ders kodları ve özel uygulamaları içerir.

- **Eğitmen:** Ali Çetinkaya ([@acetinkaya](https://github.com/acetinkaya))
- **Akademik Koordinatör:** Prof. Dr. Bahtiyar Dursun
- **Kaynak Eğitim Deposu:** [OpenCV-ile-Bilgisayarli-Goru-Uygulamalari-Veriyi-isle-Gelecegi-Kodla](https://github.com/acetinkaya/OpenCV-ile-Bilgisayarli-Goru-Uygulamalari-Veriyi-isle-Gelecegi-Kodla)
- **Kullanılan Teknolojiler:** Python, OpenCV, NumPy, Matplotlib, Pillow, CustomTkinter, Ultralytics YOLOv8, ByteTrack (`lap`)

---

## İçindekiler

- [Proje Yapısı](#proje-yapısı)
- [Kurulum ve Çalıştırma](#kurulum-ve-çalıştırma)
- [Örnek Video Uygulaması ve Çıktılar](#örnek-video-uygulaması-ve-çıktılar)
- [Kategorilere Göre Ders Kodları](#kategorilere-göre-ders-kodları)
  - [1. Kurulum ve Görüntü Temelleri](#1-kurulum-ve-görüntü-temelleri)
  - [2. Histogram ve Kontrast İyileştirme](#2-histogram-ve-kontrast-iyileştirme)
  - [3. Gürültü Azaltma ve Kenar Tespiti](#3-gürültü-azaltma-ve-kenar-tespiti)
  - [4. Eşikleme, Morfoloji ve Renk Maskeleme](#4-eşikleme-morfoloji-ve-renk-maskeleme)
  - [5. Nesne Analizi, Takip ve Arayüz Uygulamaları](#5-nesne-analizi-takip-ve-arayüz-uygulamaları)
  - [6. Su Üstü Hedef Tespiti ve Otonom Karar Destek](#6-su-üstü-hedef-tespiti-ve-otonom-karar-destek)
  - [7. Derin Öğrenme ile Nesne Tespiti ve Trafik Analizi (YOLOv8)](#7-derin-öğrenme-ile-nesne-tespiti-ve-trafik-analizi-yolov8)
  - [8. Özel Birleşik Uygulama: Üst Geçit Trafik Analizi](#8-özel-birleşik-uygulama-üst-geçit-trafik-analizi)
- [Çalıştırma Notları](#çalıştırma-notları)

---

## Proje Yapısı

```text
OpenCV-Goruntu-Isleme-Workshop/
├── test_kurulum.py                 # Windows UTF-8 uyumlu ortam kurulum testi
├── d00_ilk-kurulum.py              # İlk kurulum doğrulama betiği
├── d01_-1_goruntu_anatomisi.py     # Görüntünün NumPy matrisi olarak incelenmesi
├── ust_gecit_analizi.py            # 16., 17. ve 18. dersleri birleştiren özel trafik analizi
├── dersler/                        # Workshop boyunca işlenen tüm ders dosyaları
│   ├── d00_ilk-kurulum.py
│   ├── _3_Ders.py ... _22_ders.py
├── gorseller/                      # README önizleme görselleri ve GIF çıktısı
├── .gitignore
└── README.md
```

> **Not:** Ham test videoları (`videolar/`), geçici çıktılar (`ciktilar/`) ve indirilen YOLO model ağırlıkları (`*.pt`) dosya boyutu nedeniyle `.gitignore` ile depo dışında tutulmaktadır.

---

## Kurulum ve Çalıştırma

Proje sanal ortamını `uv` ile oluşturup gerekli kütüphaneleri yüklemek için:

```powershell
# 1. Depoyu klonlayın
git clone https://github.com/fatih1enes/OpenCV-Goruntu-Isleme-Workshop.git
cd OpenCV-Goruntu-Isleme-Workshop

# 2. Sanal ortamı oluşturup aktifleştirin
uv venv
.\.venv\Scripts\activate

# 3. Temel görüntü işleme kütüphanelerini kurun
uv pip install numpy matplotlib pillow opencv-python opencv-contrib-python scikit-image ipykernel

# 4. Arayüz (17. ders) ve YOLOv8 + takip (21-22. dersler) paketlerini kurun
uv pip install customtkinter ultralytics lap

# 5. Kurulumu doğrulayın
python test_kurulum.py
```

Herhangi bir ders dosyasını çalıştırmak için:

```powershell
python dersler/_19_Ders.py
```

---

## Örnek Video Uygulaması ve Çıktılar

### Kendi Çektiğim Örnek Video

> Bu bölüme kendi çektiğim örnek videonun işlenmiş çıktısı eklenecektir.
> GitHub'da README içine doğrudan gömebilmek için videonun kısa ve `< 10 MB` boyutunda bir `.mp4` veya `.gif` sürümü (`gorseller/ornek_video_demo.gif` ya da GitHub'ın README web editörüne sürükle-bırak ile yüklenen video bağlantısı) kullanılacaktır.

### Gerçek Videolar Üzerinde Çalışma Önizlemeleri

#### Su Üstü Hedef Tespiti (`dersler/_19_Ders.py`)

Benzetim deniz sahnesi üzerinde **kesişim kipi** (renk maskesi ∩ MOG2 hareket maskesi) ile birincil hedef tespiti:

![Su Üstü Hedef Tespiti](gorseller/19_ders_su_ustu_tespit.jpg)

#### YOLOv8s + ByteTrack ile Şerit Bazlı Trafik Analizi (`dersler/_22_ders.py`)

Üst geçit trafik videosu üzerinde çoklu araç tespiti, ID takibi, yörünge izi ve şerit yoğunluğu analizi:

![YOLOv8 Trafik Analizi](gorseller/22_ders_trafik_analizi.jpg)

![YOLOv8 Canlı Önizleme](gorseller/22_ders_trafik_demo.gif)

---

## Kategorilere Göre Ders Kodları

### 1. Kurulum ve Görüntü Temelleri

| Dosya | Konu | Ne İşe Yarar? |
|---|---|---|
| [`test_kurulum.py`](test_kurulum.py) | Ortam Testi (UTF-8) | Windows Türkçe konsollarında karakter sorunu olmadan Python, OpenCV, NumPy, Matplotlib ve Pillow sürümlerini yazdırır; `300×400` siyah tuval üzerine yeşil daire ve metin çizerek ortamı doğrular. |
| [`d00_ilk-kurulum.py`](d00_ilk-kurulum.py) / [`dersler/d00_ilk-kurulum.py`](dersler/d00_ilk-kurulum.py) | İlk Kurulum Testi | Workshop başlangıcında kütüphane sürümlerini kontrol eder ve `cv2.imshow` test penceresini açar. |
| [`d01_-1_goruntu_anatomisi.py`](d01_-1_goruntu_anatomisi.py) | Görüntünün Anatomisi | `cv2.imread` ile görüntü okuma ve boş dosya kontrolü yapar (dosya yoksa sentetik sahne üretir); `.shape` üzerinden yükseklik, genişlik ve kanal sayısını yazdırır. |
| [`dersler/_3_Ders.py`](dersler/_3_Ders.py) | ROI, Döndürme ve Dijital Zoom | NumPy dilimlemesi (`[y1:y2, x1:x2]`) ile ilgi alanı seçip yalnızca o bölgeyi bulanıklaştırır; `cv2.getRotationMatrix2D` / `cv2.warpAffine` ile 30° döndürme ve 2× dijital yakınlaştırma yapar; 4'lü panelde gösterir. |
| [`dersler/_4_Ders.py`](dersler/_4_Ders.py) | Görüntü Aritmetiği ve Canlı Filigran | NumPy taşma hatasını (`250 + 20 = 14`) ile doyuran `cv2.add` (`255`) farkını gösterir. Kamera/video üzerine yarı saydam filigran ekler (`+`/`-`: saydamlık, `w`/`s`: parlaklık, `k`: kare kaydet, `q`: çıkış). |
| [`dersler/_5_Ders.py`](dersler/_5_Ders.py) | Video İşleme ve Kayıt | Canlı kamera veya video akışına GaussianBlur + Canny yeşil kenar bindirmesi uygular; `REC` göstergesiyle `cv2.VideoWriter` kullanarak `ciktilar/islenmis_video.mp4` dosyasını kaydeder. |

### 2. Histogram ve Kontrast İyileştirme

| Dosya | Konu | Ne İşe Yarar? |
|---|---|---|
| [`dersler/_6_Ders.py`](dersler/_6_Ders.py) | Histogram Çizimi ve Pozlama Teşhisi | Yeniden kullanılabilir `histogram_ciz` ve `histogram_yorumla` fonksiyonlarını sunar. Ortalama ve standart sapmaya göre karanlık, düşük kontrastlı, normal ve parlak sentetik sahneleri teşhis edip yan yana gösterir. |
| [`dersler/_7_Ders.py`](dersler/_7_Ders.py) | Kontrast İyileştirme Kıyaslaması | Kontrast germe (`cv2.normalize`), global histogram eşitleme (`cv2.equalizeHist`) ve **CLAHE** yöntemlerini düzgün ve dengesiz ışıklı sahnelerde yerel kontrast ölçümüyle kıyaslar. Renkli görüntüde BGR eşitleme ile doğru yol olan **LAB + CLAHE** farkını gösterir. |
| [`dersler/_8_Ders.py`](dersler/_8_Ders.py) | Canlı Histogram Görüntüleyici | Kamera veya yedek video üzerinde canlı histogram ve pozlama teşhisi üretir. Klavyeyle mod değişimi sağlar (`o`: orijinal, `g`: germe, `e`: eşitleme, `c`: CLAHE, `q`: çıkış). |

### 3. Gürültü Azaltma ve Kenar Tespiti

| Dosya | Konu | Ne İşe Yarar? |
|---|---|---|
| [`dersler/_9_Ders.py`](dersler/_9_Ders.py) | Gürültü Simülasyonu ve PSNR Yarışı | Sentetik **Gauss** ve **tuz-biber** gürültüsü üretir; 5×5 çekirdekli Ortalama (`cv2.blur`), Gauss (`cv2.GaussianBlur`) ve Medyan (`cv2.medianBlur`) filtrelerini **PSNR (dB)** puanıyla yarıştırır. |
| [`dersler/_10_ders.py`](dersler/_10_ders.py) | Canlı Gürültü Temizleme ve Keskinlik | Canlı akışta ortalama, Gauss, medyan ve kenar koruyan **bilateral** filtreleri uygular; büyütülmüş fark haritası (`cv2.absdiff`), FPS ve Laplacian varyansıyla keskinlik ölçümü sunar (`1–5`: filtre, `+`/`-`: çekirdek, `q`: çıkış). |
| [`dersler/_11_ders.py`](dersler/_11_ders.py) | Sobel ve Canny Kenar Tespiti | Canny öncesi GaussianBlur'un gürültüyü nasıl bastırdığını, **Sobel X/Y** yönlü türevlerini ve gradyan büyüklüğünü görselleştirir; farklı `(alt, üst)` eşik çiftlerinin kenar piksel sayılarını karşılaştırır. |

### 4. Eşikleme, Morfoloji ve Renk Maskeleme

| Dosya | Konu | Ne İşe Yarar? |
|---|---|---|
| [`dersler/_12_ders.py`](dersler/_12_ders.py) | Canlı Adaptif Eşikleme ve Otsu | Orijinal görüntü, sabit eşik, otomatik **Otsu** ve adaptif eşiklemeyi (`GAUSSIAN_C` / `MEAN_C`) 4 panelde canlı karşılaştırır (`w`/`s`: eşik, `e`/`d`: blok, `r`/`f`: sabit C, `m`: yöntem, `q`: çıkış). |
| [`dersler/_13_Ders.py`](dersler/_13_Ders.py) | Morfolojik İşlemler | Lekeli ve delikli bir test maskesinde aşınma (`erode`), genişleme (`dilate`), açma (`MORPH_OPEN`), kapama (`MORPH_CLOSE`) ve standart **açma + kapama** reçetesini parça/delik sayısıyla kıyaslar. |
| [`dersler/_14_Ders.py`](dersler/_14_Ders.py) | Canlı Renk Maskesi + Morfoloji | HSV Trackbar paneli sunar; dairesel Hue ortalamasıyla ekran ortasındaki nesnenin rengini öğrenir (`p`), kırmızı için çift aralık sarması yapar ve morfoloji etkisini canlı açıp kapatır (`m`). |

### 5. Nesne Analizi, Takip ve Arayüz Uygulamaları

| Dosya | Konu | Ne İşe Yarar? |
|---|---|---|
| [`dersler/_15_Ders.py`](dersler/_15_Ders.py) | Kontur, Bounding Box ve Centroid | `cv2.findContours`, `cv2.boundingRect` ve `cv2.moments` ile nesne alanı, ağırlık merkezi ve en/boy oranını hesaplar; farklı `asgari_alan` eşiklerinin gürültü eleme üzerindeki etkisini gösterir. |
| [`dersler/_16_Ders.py`](dersler/_16_Ders.py) | Nesne Takibi ve Yönlü Çizgi Sayacı | Öklid mesafesine dayalı `MerkezIzleyici` (kalıcı ID, yörünge izi, kayıp kare sabrı) ve çizgi geçişlerini çift yönlü sayan `CizgiSayaci` sınıflarını içerir. |
| [`dersler/_17_Ders.py`](dersler/_17_Ders.py) | Modern Masaüstü Arayüzü (GUI) | `customtkinter` ile video/kamera açma, eşik/parlaklık/kontrast/hız ayarlama, fareyle çokgen ROI şerit çizme, canlı analiz raporu, ekran görüntüsü ve video kaydı almayı sağlayan arayüz iskeletidir. |
| [`dersler/_18_Ders.py`](dersler/_18_Ders.py) | KVKK Uyumlu Veri Maskeleme | Haar Cascade ile yüz ve morfoloji+en/boy oranıyla plaka adayı tespit eder; **blur**, **mozaik** ve **düz kapatma** yöntemlerini canlı kamera, resim seçimi veya karşılaştırma kipinde uygular (`y`, `i`, `s`, `q`). |

### 6. Su Üstü Hedef Tespiti ve Otonom Karar Destek

| Dosya | Konu | Ne İşe Yarar? |
|---|---|---|
| [`dersler/_19_Ders.py`](dersler/_19_Ders.py) | Su Üstü Hedef Tespiti | İHA/deniz sahnelerinde LAB+CLAHE dengeleme, otomatik su rengi öğrenme, güneş parlaması bastırma, ufuk çizgisi kırpma ve MOG2 hareket maskesiyle hedef tespit eder (`1`: renk, `2`: hareket, `3`: kesişim, `o`: yeniden öğren, `u`/`j`: ufuk, `q`: çıkış). |
| [`dersler/_20_ders.py`](dersler/_20_ders.py) | Otonom Karar Destek Sistemi | Tespit edilen hedefleri izler; `KomutUretici` ile yönlendirme (`SOLA DON` / `SAGA DON` / `ILERI GIT`), `Kalibrasyon` + `HizTakipcisi` ile yaklaşık mesafe/hız (km/h) ve `YasakBolge` ile ihlal alarmı üretir. Telemetriyi `ciktilar/telemetri.json` dosyasına yazar. |

### 7. Derin Öğrenme ile Nesne Tespiti ve Trafik Analizi (YOLOv8)

| Dosya | Konu | Ne İşe Yarar? |
|---|---|---|
| [`dersler/_21_ders.py`](dersler/_21_ders.py) | YOLOv8 Canlı Nesne Tespiti | `ultralytics` YOLOv8 ile canlı kamera, resim (4'lü güven eşiği deneyi + `yolov8n.pt` / `yolov8s.pt` hız kıyası) ve video seçimi menüsü sunar (`+`/`-`: güven eşiği, `t`: trafik/tüm sınıflar, `q`: çıkış). |
| [`dersler/_22_ders.py`](dersler/_22_ders.py) | YOLOv8 + ByteTrack Yol Güvenliği Analizi | `model.track(..., tracker="bytetrack.yaml")` ile araçları takip eder; sol/sağ şerit poligonlarında anlık ve benzersiz toplam araç sayımı ile yoğunluk durumu (`AKICI` / `ORTA` / `YOGUN`) hesaplar (`a`/`z`: kare atlama, `+`/`-`: güven eşiği, `q`: çıkış). Çıktıyı `ciktilar/trafik_analizi.json` olarak kaydeder. |

### 8. Özel Birleşik Uygulama: Üst Geçit Trafik Analizi

| Dosya | Konu | Ne İşe Yarar? |
|---|---|---|
| [`ust_gecit_analizi.py`](ust_gecit_analizi.py) | Üst Geçit Trafik Analizi | Workshop'taki **16. Ders** (takip & çizgi sayımı), **17. Ders** (fareyle çokgen ROI bölge çizimi) ve **18. Ders** (plaka adayı tespiti & KVKK blurlama) modüllerini tek uygulamada birleştirir. Video seçilmezse yapay test sahnesi açar. |

`ust_gecit_analizi.py` klavye kontrolleri:
- `1` / `2`: Yeşil / Kırmızı bölge çizimi (sol tık nokta ekler, sağ tık tamamlar) · `c`: Bölgeleri temizle
- `w` / `s`: Sayım çizgisini yukarı / aşağı taşı
- `p`: Plaka tespitini aç/kapa · `b`: Plaka blurlamayı (KVKK) aç/kapa
- `Boşluk`: Duraklat/Devam · `k`: Ekran görüntüsü · `r`: Video kaydı · `q`: Çıkış

---

## Çalıştırma Notları

- `dersler/_7_Ders.py` ve `dersler/_8_Ders.py`, eski dosya adıyla `from d03_01_histogram_analizi import ...` satırını kullanır; bu yardımcı modül depoda `dersler/_6_Ders.py` adıyla yer almaktadır.
- `dersler/_19_Ders.py` ve `dersler/_20_ders.py` varsayılan olarak `calistir(None)` ile benzetim sahnesinde çalışır; kendi videonuzda denemek için dosya sonundaki satıra video yolunu (`calistir("videolar/ornek.mp4")`) verebilirsiniz.
- `dersler/_22_ders.py` varsayılan olarak `veri/video/trafik.mp4` yolunu arar; bulunamazsa kamerayı açar. Kendi videonuzu `KAYNAK` değişkenine tanımlayabilirsiniz.
