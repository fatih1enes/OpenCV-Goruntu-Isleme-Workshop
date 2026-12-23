# Görüntü İşleme Çalışmalarım

İlim Yayma Cemiyeti & Alaca Teknoloji Takımı **İYC Tech Workshop** kapsamında işlenen Python ve OpenCV ders kodlarını ve kendi birleşik trafik analizi denememi bu depoda topladım.

## Dosya Listesi

| Dosya | Konu | Açıklama |
|---|---|---|
| [`test_kurulum.py`](test_kurulum.py) | Kurulum | Sürümleri kontrol edip siyah tuvalde test şekli çizer (UTF-8 uyumlu). |
| [`d00_ilk-kurulum.py`](d00_ilk-kurulum.py) | Kurulum | İlk kurulum doğrulama betiği (`dersler/` içinde de kopyası var). |
| [`d01_-1_goruntu_anatomisi.py`](d01_-1_goruntu_anatomisi.py) | Temel | Resmi okuyup boyut ve kanal bilgisini (`shape`) ekrana yazar. |
| [`dersler/_3_Ders.py`](dersler/_3_Ders.py) | Temel | Bölge (ROI) kesip bulanıklaştırır, 30° döndürme ve 2x zoom yapar. |
| [`dersler/_4_Ders.py`](dersler/_4_Ders.py) | Temel | NumPy taşmasıyla `cv2.add` farkını gösterir, canlı filigran ve parlaklık ayarlar. |
| [`dersler/_5_Ders.py`](dersler/_5_Ders.py) | Video | Canlı görüntüye Canny kenar bindirip `mp4` olarak kaydeder. |
| [`dersler/_6_Ders.py`](dersler/_6_Ders.py) | Histogram | Gri görüntünün histogramını çizer, parlaklık/kontrast teşhisi koyar. |
| [`dersler/_7_Ders.py`](dersler/_7_Ders.py) | Kontrast | Germe, eşitleme ve CLAHE kıyaslaması yapar (renklide LAB + CLAHE). |
| [`dersler/_8_Ders.py`](dersler/_8_Ders.py) | Histogram | Kamera/video üzerinde canlı histogram ve klavyeyle mod geçişi sunar. |
| [`dersler/_9_Ders.py`](dersler/_9_Ders.py) | Filtreleme | Gauss ve tuz-biber gürültüsünde filtreleri PSNR puanıyla yarıştırır. |
| [`dersler/_10_ders.py`](dersler/_10_ders.py) | Filtreleme | Canlıda 4 filtreyi FPS, fark görüntüsü ve keskinlikle kıyaslar. |
| [`dersler/_11_ders.py`](dersler/_11_ders.py) | Kenar | Sobel X/Y, Canny öncesi bulanıklaştırma ve eşik denemeleri içerir. |
| [`dersler/_12_ders.py`](dersler/_12_ders.py) | Eşikleme | Sabit eşik, Otsu ve adaptif eşiklemeyi 4 panelde canlı gösterir. |
| [`dersler/_13_Ders.py`](dersler/_13_Ders.py) | Morfoloji | Aşınma, genişleme, açma ve kapama işlemlerini maskede karşılaştırır. |
| [`dersler/_14_Ders.py`](dersler/_14_Ders.py) | Renk | HSV kaydırıcılarıyla maske çıkarır, `p` ile renk öğrenir. |
| [`dersler/_15_Ders.py`](dersler/_15_Ders.py) | Kontur | Alan filtresiyle nesneleri bulur, kutu ve ağırlık merkezi çizer. |
| [`dersler/_16_Ders.py`](dersler/_16_Ders.py) | Takip | Nesnelere ID atayıp iz çizer, çizgiden geçenleri çift yönlü sayar. |
| [`dersler/_17_Ders.py`](dersler/_17_Ders.py) | Arayüz | `customtkinter` ile video açma, ROI çizme, ayar ve kayıt arayüzü. |
| [`dersler/_18_Ders.py`](dersler/_18_Ders.py) | KVKK | Yüz ve plaka adayı bulup blur, mozaik veya düz kapatma uygular. |
| [`dersler/_19_Ders.py`](dersler/_19_Ders.py) | İHA / Deniz | Renk ve MOG2 hareket maskesi kesişimiyle su üstü hedef tespit eder. |
| [`dersler/_20_ders.py`](dersler/_20_ders.py) | Otonom | Yön komutu, tahmini hız/mesafe, yasak bölge alarmı ve JSON telemetri üretir. |
| [`dersler/_21_ders.py`](dersler/_21_ders.py) | YOLOv8 | Kamera, resim veya videoda tespit, eşik deneyi ve `n`/`s` hız kıyası yapar. |
| [`dersler/_22_ders.py`](dersler/_22_ders.py) | YOLOv8 | ByteTrack ile araç takibi, şerit yoğunluğu sayımı ve JSON raporu çıkarır. |
| [`ust_gecit_analizi.py`](ust_gecit_analizi.py) | Uygulama | 16., 17. ve 18. dersleri (sayım + ROI + plaka blurlama) üst geçit videosu için birleştirdiğim dosya. |

## Kurulum ve Çalıştırma

Sanal ortamı `uv` ile açıp kullandığım paketleri yüklemek için:

```powershell
uv venv
.\.venv\Scripts\activate
uv pip install numpy matplotlib pillow opencv-python opencv-contrib-python scikit-image ipykernel customtkinter ultralytics lap
```

Dosyaları doğrudan çalıştırabilirsiniz:

```powershell
python test_kurulum.py
python dersler/_22_ders.py
python ust_gecit_analizi.py
```

## Örnek Çıktılar

### Kendi Çektiğim Videolar Üzerinde YOLOv8s + ByteTrack

Kendi çektiğim 8K üst geçit videolarını (`960x540` ölçekleyerek) `dersler/_22_ders.py` ile çalıştırdığım sonuçlar:

![Kendi videom 1 trafik analizi](gorseller/kendi_video_1.jpg)

![Kendi videom 1 önizleme](gorseller/kendi_video_1.gif)

![Kendi videom 2 trafik analizi](gorseller/kendi_video_2.jpg)

![Kendi videom 2 önizleme](gorseller/kendi_video_2.gif)

### Ders Videoları ve Benzetim Çıktıları

Ders 19'un benzetim sahnesinde kesişim kipi çıktısı:

![Su üstü hedef tespiti](gorseller/19_ders_su_ustu_tespit.jpg)

Ders 22 (YOLOv8s + ByteTrack) kodunun dersteki trafik videosu üzerindeki çıktısı:

![YOLOv8 trafik analizi](gorseller/22_ders_trafik_analizi.jpg)

![Trafik analizi önizleme](gorseller/22_ders_trafik_demo.gif)

## Notlar

- Ham videolar, indirilen `.pt` model ağırlıkları ve oluşan `ciktilar/` klasörü boyut nedeniyle `.gitignore` ile hariç tutuldu.
- `_7_Ders.py` ve `_8_Ders.py` içinde eski modül adı (`d03_01_histogram_analizi`) yazıyor; depodaki karşılığı `_6_Ders.py`.
- Ders kodlarının kaynağı eğitmen Ali Çetinkaya'nın ([github.com/acetinkaya](https://github.com/acetinkaya)) atölye deposudur.
