# Laptop Fuzzy System

Bu proje, bulanik mantik kullanarak laptop icin akilli performans modu oneren bir karar destek sistemidir. Sistem; CPU sicakligi, RAM kullanimi, batarya seviyesi ve kullanim senaryosu / is yuku degerlerini birlikte degerlendirir. Sonuc olarak 0-100 araliginda bir performans skoru, onerilen sistem modu, fan seviyesi ve kullaniciya yonelik oneriler uretir.

## Proje Amaci

Laptop performans yonetimi tek bir esik degeriyle aciklanamaz. Yuksek RAM kullanimi daha fazla performans ihtiyacini gosterebilirken, dusuk batarya seviyesi guc tasarrufunu oncelikli hale getirebilir. Bu proje, bu belirsiz durumlari bulanik mantik ile modelleyerek daha esnek ve insan dusuncesine daha yakin kararlar uretmeyi amaclar.

## Gelismis Ozellikler

- Dorduncu girdi olarak kullanim senaryosu / is yuku eklendi.
- Hazir senaryolar eklendi: ders/ofis, yazilim gelistirme, oyun/render, dusuk batarya, asiri isinma ve video izleme.
- Performans skoru gauge grafik ile gorsellestirildi.
- Arayuzde `Performansi Hesapla` butonu bulunur.
- Sistem performans modunun yaninda fan seviyesi ve tahmini enerji tuketimi onerir.
- Aktif karar aciklamalari ve kullanici onerileri eklendi.
- Bulanik kural tabani arayuzde tablo olarak gosterilir.
- Aktif kural aktivasyon dereceleri 0-1 araliginda hesaplanir, tablo ve grafik olarak gosterilir.
- Senaryo karsilastirma tablosu eklendi.
- `test_cases.py` dosyasi ornek dogrulama senaryolariyla dolduruldu.
- `report/Laptop_Fuzzy_System_Proje_Raporu.docx` dosyasi proje raporu olarak eklendi.

## Kullanilan Teknolojiler

- Python
- Streamlit
- NumPy
- scikit-fuzzy
- Matplotlib

## Proje Dosyalari

- `app.py`: Streamlit tabanli gelismis dashboard arayuzunu icerir.
- `fuzzy_logic.py`: Bulanik degiskenler, uyelik fonksiyonlari, kural tabani, kural aktivasyonlari, senaryolar ve degerlendirme fonksiyonlari bu dosyada yer alir.
- `test_cases.py`: Sistemin beklenen davranislarini kontrol eden ornek test senaryolarini icerir.
- `requirements.txt`: Projenin ihtiyac duydugu Python paketlerini listeler.
- `report/Laptop_Fuzzy_System_Proje_Raporu.docx`: Proje raporunu icerir.

## Girdi Degiskenleri

| Degisken | Aralik | Bulanik Kumeler |
| --- | --- | --- |
| CPU sicakligi | 30-100 C | low, medium, high |
| RAM kullanimi | 0-100 % | low, medium, high |
| Batarya seviyesi | 0-100 % | critical, normal, high |
| Is yuku / kullanim senaryosu | 0-100 % | light, normal, heavy |

## Cikti Degiskeni

Sistemin ana ciktisi `performance` degiskenidir ve 0-100 araliginda bir skor uretir.

| Skor Araligi | Onerilen Mod |
| --- | --- |
| 0-25 | Guc Tasarrufu |
| 26-50 | Dengeli |
| 51-75 | Performans |
| 76-100 | Maksimum Performans |

## Bulanik Mantik Yapisi

Projede Mamdani tipi bulanik cikarim yapisi kullanilmistir. Girdi ve cikti degiskenleri icin ucgen (`trimf`) ve yamuk (`trapmf`) uyelik fonksiyonlari tanimlanmistir. Sistem 20 adet bulanik karar kurali kullanir.

Ornek kurallar:

- Batarya kritikse sistem guc tasarrufuna yonelir.
- CPU sicakligi yuksekse maksimum performans sinirlandirilir.
- CPU dusuk, RAM yuksek, batarya yuksek ve is yuku agirsa maksimum performans onerilir.
- Is yuku hafif ve batarya normal/yuksekse dengeli mod onerilir.

## Arayuz Ozellikleri

- Slider araciligiyla manuel giris.
- Hazir senaryo secimi.
- Hesapla butonu ile sonuc uretme.
- Sayisal performans skoru.
- Grafiksel performans gostergesi.
- Uyelik fonksiyonu grafikleri.
- Aktif kural aktivasyon grafigi.
- Aktif kural tablosu.
- Senaryo karsilastirma tablosu.

## Kurulum

Projeyi calistirmak icin Python kurulu olmalidir. Gerekli paketleri yuklemek icin:

```bash
pip install -r requirements.txt
```

## Calistirma

Proje klasorunde asagidaki komutu calistirin:

```bash
streamlit run app.py
```

## Testleri Calistirma

Ornek test senaryolarini calistirmak icin:

```bash
python test_cases.py
```

## Sunumda Vurgulanabilecek Noktalar

- Proje yalnizca arayuz degil, karar destek sistemi olarak tasarlanmistir.
- Sistem kesin esikler yerine bulanik uyelik fonksiyonlari kullanir.
- Ayni CPU veya RAM degeri, batarya ve is yuku durumuna gore farkli sonuclar uretebilir.
- Arayuzde hem sonuc hem de sonucun nedenleri aciklanir.
- Aktif kurallarin aktivasyon dereceleri gosterildigi icin sistemin karar sureci aciklanabilirdir.
- Hazir senaryo karsilastirmalari sayesinde sistemin farkli kosullardaki davranisi kolayca gosterilebilir.

## Teslim Kontrol Listesi

- Kaynak kodlar: `app.py`, `fuzzy_logic.py`, `test_cases.py`
- Rapor: `report/Laptop_Fuzzy_System_Proje_Raporu.docx`
- README: `README.md`
- Gereksinimler: `requirements.txt`
- GitHub teslimi icin klasor public bir depoya yuklenmelidir.
