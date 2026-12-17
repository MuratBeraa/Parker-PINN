# İlerleme — Parker PINN projesi

Hedef: Güneş rüzgârını (Parker modeli) sıfırdan anlayıp PINN ile çözmek.
Müfredat: https://claude.ai/artifact/5JbwzcKmW7UTkLQ2YyddHX
Başlangıç: 7 Aralık 2026

## Durum (12 Aralık 2026)

TUR 1 — KIVILCIM
- [x] M0  Ortam, repo, ilk grafik          7 Ara
- [x] M1  Fonksiyonlar, log-log            8 Ara
- [x] M2  Limit, süreklilik, 0/0           9 Ara
- [x] M3  Türev                            8-12 Ara
      - [x] 3.1 Tanım, kuvvet kuralı
      - [x] 3.2 Kodla keşif (türev tablosu)
      - [x] 3.3 Kâğıtta ispat
      - [x] 3.4 Merkezi fark, hata analizi
- [ ] M3 CHECKPOINT                        <-- BURADAYIZ
- [ ] M4  İntegral
- [ ] M5  ODE + Euler/RK4
- [ ] M6  Sinir ağı, backprop
- [ ] M7  İLK PINN
- [ ] Tur 1 kapanışı: Parker'ı PINN'e ver, başarısız ol, hipotez yaz

TUR 2 (M8-M15) ve TUR 3 (M16-M20): başlanmadı

## Öğrenilenler

### Matematik
- Türev tanımı: f'(x) = lim(h→0) [f(x+h)-f(x)]/h ; kesen -> teğet
- Kuvvet kuralı (negatif ve kesirli üslerle), çarpım kuralı, zincir kuralı (kutu yöntemi)
- Türev tablosu: x^n, sin, cos, e^x, ln x — hem ölçüldü hem ispatlandı
- Kapalı türev: e^y = x üzerinden (ln x)' = 1/x
- Logaritmik türev: (1/v)(dv/dr) = göreli değişim hızı
- Limitler: sin h/h -> 1 (radyan), (1-cos h)/h^2 -> 0.5, (cos h - 1)/h -> 0
- (1+1/n)^n -> e, (e^h - 1)/h -> 1, (a^h - 1)/h -> ln a
- Sıkıştırma teoremi ile sin h/h ispatı (L'Hopital kısır döngüsünden kaçış)
- Süreklilik, kaldırılabilir süreksizlik
- Log-log eksen: eğim = üs, kesişim = ln(katsayı)

### Sayısal analiz
- İleri fark: hata ~ h,  optimal h ≈ sqrt(eps) ≈ 1e-8
- Merkezi fark: hata ~ h^2, optimal h ≈ eps^(1/3) ≈ 6e-6
- Merkezi fark 2. dereceye kadar polinomlarda TAM sonuç verir
- float64 eps = 2.2e-16
- Felaket sadeleşme: yakın sayıların farkı; özdeşlikle yeniden yazarak kurtarma
  ornek: (1-cos h)/h^2 -> 2 sin^2(h/2)/h^2
- Hata U eğrisi: kesme hatası azalır, yuvarlama hatası artar, optimum ortada
- Her sonucu ikinci bir yolla doğrula

### Python / numpy
- Dizi, eleman eleman işlem, np.sin/cos/exp/log (log = ln)
- Fonksiyonu parametre olarak geçirme, lambda
- assert ile kendi kendini test (gerçek bir hatayı yakaladı: / h * 2)
- f-string biçimlendirme: :.3e, :.10f, :2d
- İşlem önceliği: / ve * soldan sağa, parantez şart
- Python'da örtük çarpma yok: 2(x) hata verir
- Bilimsel gösterim 1e-5 sadece sayılarla; xe2 diye bir şey yok

### Fizik bağlantısı
- 1/r^2 yasasının kökeni: küre yüzeyi 4*pi*r^2
- Kütle korunumu: rho * v * r^2 = C
- Logaritmik hâli: (1/rho)(drho/dr) + (1/v)(dv/dr) + 2/r = 0
- v sabitken bu denklemden rho ~ 1/r^2 çıkıyor (M0'ın grafiği)
- Gerçek rüzgârda v artıyor, dolayısıyla yoğunluk 1/r^2'den daha hızlı düşüyor

## Dosyalar
- module_02/m2_limit.py   — limitler, felaket sadeleşme, kararlı yeniden yazım
- module_03/m3_turev.py   — ileri/merkezi fark, türev tablosu keşfi
- fikirler.md             — ertelenen konular

## Takıldığım yerler (tekrar bak)
- r artınca 1/r^2 DÜŞER, artmaz (yön karıştırma)
- Zincir kuralında gereksiz y' ekleme: kutuda bilinen ifade varsa türevini hesapla,
  bilinmeyen fonksiyon varsa sembol bırak, değişkenin kendisi ise 1
- (x+h)^3 açılımında işaretler: (2+h)^3 hepsi artı, (2-h)^3 tek kuvvetliler eksi
- Bölme sadeleştirme: 24h / 2h = 12, 12h değil
- Sonlu fark sonucunda her zaman kontrol et: h->0 gerçek türevi vermeli

## Açık işler
- Zincir kuralı alıştırmaları A, B, C, E düzeltmeleri gönderilmedi
- p = rho * cs^2 logaritmik türev alıştırması yapılmadı

## Sonraki adım
M3 checkpoint testi, sonra Modül 4 (integral).

## Çalışma protokolü
1. Anlatım (fiziksel benzetmeyle)
2. Kâğıt alıştırması
3. Python'da doğrulama
4. Kapı (kâğıtsız anlatım)
5. Bu dosyayı güncelle + commit

- [x] M4  İntegral                         13 Ara
      4.1 Riemann toplamı, alan = birikim
      4.2 Kalkülüsün temel teoremi, integral tablosu
      4.3 Yerine koyma (zincir kuralının tersi)
      4.4 Yamuk kuralı, hata ~ h^2, çöküş YOK (toplama vs çıkarma)
      İlk ODE çözümü: (1/rho)(drho/dr) = -2/r  ->  rho = A/r^2
      Parker'ın kapalı çözümü integralle çıkarıldı (boyutsuz hâlde)