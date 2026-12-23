# OpenCV Görüntü İşleme Workshop

İlim Yayma Cemiyeti & Alaca Teknoloji Takımı tarafından düzenlenen **İYC Tech Workshop** kapsamındaki Python ve OpenCV ders çalışmalarını bu depoda topladım.

> **Eğitmen:** Ali Çetinkaya ([github.com/acetinkaya](https://github.com/acetinkaya))  
> **Kaynak:** [OpenCV-ile-Bilgisayarli-Goru-Uygulamalari](https://github.com/acetinkaya/OpenCV-ile-Bilgisayarli-Goru-Uygulamalari-Veriyi-isle-Gelecegi-Kodla)

## Örnek Çıktılar

Üst geçit trafik videosu 1:

![Trafik videosu 1](gorseller/kendi_video_1.jpg)

![Trafik videosu 1 önizleme](gorseller/kendi_video_1.gif)

Üst geçit trafik videosu 2:

![Trafik videosu 2](gorseller/kendi_video_2.jpg)

![Trafik videosu 2 önizleme](gorseller/kendi_video_2.gif)

Su üstü hedef tespiti (örnek sahne):

![Su üstü hedef tespiti](gorseller/19_ders_su_ustu_tespit.jpg)

Otoyol trafik videosu:

![Otoyol trafik videosu](gorseller/22_ders_trafik_analizi.jpg)

![Otoyol trafik videosu önizleme](gorseller/22_ders_trafik_demo.gif)

## Kurulum ve Çalıştırma

```powershell
uv venv
.\.venv\Scripts\activate
uv pip install numpy matplotlib pillow opencv-python opencv-contrib-python scikit-image ipykernel customtkinter ultralytics lap
```

Çalıştırmak için:

```powershell
python test_kurulum.py
python dersler/_22_ders.py
```

## Dosyalar

| Dosya | Konu | Ne Yapar? |
|---|---|---|
| [`test_kurulum.py`](test_kurulum.py) | Kurulum | Kurulumun çalışıp çalışmadığını test eder, sürümleri yazdırır ve örnek pencere açar. |
| [`d00_ilk-kurulum.py`](d00_ilk-kurulum.py) | Kurulum | İlk kurulum test dosyası (`dersler/` içinde de var). |
| [`d01_-1_goruntu_anatomisi.py`](d01_-1_goruntu_anatomisi.py) | Temel | Bir resmi açıp genişlik, yükseklik ve kanal sayısını ekrana yazar. |
| [`dersler/_3_Ders.py`](dersler/_3_Ders.py) | Temel | Resimden bölge seçme, bulanıklaştırma, döndürme ve yakınlaştırma yapar. |
| [`dersler/_4_Ders.py`](dersler/_4_Ders.py) | Temel | Görüntü parlaklığı ayarlar ve kamera/video üstüne yazı (filigran) ekler. |
| [`dersler/_5_Ders.py`](dersler/_5_Ders.py) | Video | Canlı görüntüdeki kenarları bulup video olarak kaydeder. |
| [`dersler/_6_Ders.py`](dersler/_6_Ders.py) | Parlaklık | Resmin parlaklık grafiğini (histogram) çizip karanlık/parlak diye yorumlar. |
| [`dersler/_7_Ders.py`](dersler/_7_Ders.py) | Kontrast | Farklı kontrast iyileştirme yöntemlerini yan yana karşılaştırır. |
| [`dersler/_8_Ders.py`](dersler/_8_Ders.py) | Parlaklık | Kamera veya videoda canlı parlaklık grafiğini gösterir. |
| [`dersler/_9_Ders.py`](dersler/_9_Ders.py) | Filtreleme | Görüntüdeki gürültüyü temizleyen filtreleri karşılaştırır. |
| [`dersler/_10_ders.py`](dersler/_10_ders.py) | Filtreleme | Canlı görüntüde farklı yumuşatma filtrelerini dener. |
| [`dersler/_11_ders.py`](dersler/_11_ders.py) | Kenar | Resimdeki nesne kenarlarını farklı ayarlarla bulup karşılaştırır. |
| [`dersler/_12_ders.py`](dersler/_12_ders.py) | Siyah-Beyaz | Görüntüyü siyah-beyaza çeviren yöntemleri canlı karşılaştırır. |
| [`dersler/_13_Ders.py`](dersler/_13_Ders.py) | Maske | Maske üzerindeki lekeleri ve boşlukları temizleme yöntemlerini gösterir. |
| [`dersler/_14_Ders.py`](dersler/_14_Ders.py) | Renk | Seçilen renkteki bölgeleri kamerada/videoda ayırıp gösterir. |
| [`dersler/_15_Ders.py`](dersler/_15_Ders.py) | Nesne | Görüntüdeki nesneleri bulup etraflarına kutu ve merkez noktası çizer. |
| [`dersler/_16_Ders.py`](dersler/_16_Ders.py) | Takip | Hareket eden nesneleri takip edip çizgiyi geçenleri sayar. |
| [`dersler/_17_Ders.py`](dersler/_17_Ders.py) | Arayüz | Video açma, alan seçme ve ayar yapma için masaüstü penceresi oluşturur. |
| [`dersler/_18_Ders.py`](dersler/_18_Ders.py) | Gizlilik | Yüz ve plaka gibi bölgeleri bulanıklaştırır veya kapatır. |
| [`dersler/_19_Ders.py`](dersler/_19_Ders.py) | Su Üstü | Deniz sahnesinde renk ve hareketle hedef bulmaya çalışır. |
| [`dersler/_20_ders.py`](dersler/_20_ders.py) | Takip / Alarm | Hedefe göre yön, tahmini hız/mesafe ve yasak bölge uyarısı verir. |
| [`dersler/_21_ders.py`](dersler/_21_ders.py) | YOLO | Kamera, resim veya videoda hazır modelle nesne (araç, insan vb.) tespit eder. |
| [`dersler/_22_ders.py`](dersler/_22_ders.py) | Trafik | Videodaki araçları takip edip sol/sağ şeritte sayar ve yoğunluğu gösterir. |
| [`ust_gecit_analizi.py`](ust_gecit_analizi.py) | Trafik | Üst geçit videosu için araç sayımı, alan seçimi ve plaka bulanıklaştırma denemesi. |
