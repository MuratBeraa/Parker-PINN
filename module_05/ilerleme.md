# İlerleme — Parker PINN projesi

Hedef: Güneş rüzgârını (Parker modeli) sıfırdan anlayıp PINN ile çözmek.
Müfredat: https://claude.ai/artifact/5JbwzcKmW7UTkLQ2YyddHX
Başlangıç: 7 Aralık 2026

## Durum (17 Aralık 2026)

TUR 1 — KIVILCIM
- [x] M0  Ortam, repo, ilk grafik              7 Ara
- [x] M1  Fonksiyonlar, log-log                8 Ara
- [x] M2  Limit, süreklilik, 0/0               9 Ara
- [x] M3  Türev (3.1–3.4)                      8–12 Ara
- [x] M3  CHECKPOINT                           12 Ara
- [x] M4  İntegral (4.1–4.4)                   13 Ara
- [x] M5  Diferansiyel denklemler (5.1–5.6)    14–17 Ara
- [ ] M6  Sinir ağı, backprop                  <-- BURADAYIZ
- [ ] M7  İLK PINN
- [ ] Tur 1 kapanışı: Parker'ı PINN'e ver, başarısız ol, hipotez yaz

TUR 2 (M8–M15) ve TUR 3 (M16–M20): başlanmadı

## Öğrenilenler

### Matematik
- Türev tanımı: f'(x) = lim(h→0)[f(x+h)−f(x)]/h ; kesen → teğet
- Kuvvet, çarpım, zincir kuralı (kutu yöntemi: f'(□)·□')
- Türev tablosu: x^n, sin, cos, e^x, ln x — ölçümle keşfedildi, kâğıtta ispatlandı
- Kapalı türev (e^y = x üzerinden (ln x)' = 1/x)
- Logaritmik türev: (1/v)(dv/dr) = göreli değişim hızı
- Limitler: sin h/h → 1 (radyan), (1−cos h)/h² → 0.5, (cos h−1)/h → 0,
  (1+1/n)^n → e, (e^h−1)/h → 1, (a^h−1)/h → ln a
- Sıkıştırma teoremi ile sin h/h ispatı (L'Hopital döngüsünden kaçış)
- İntegral: Riemann toplamı, temel teorem, integral tablosu, yerine koyma
- d ve Δ: Δ ölçülebilir fark, d limit alınmış hâli; dx tek başına sayı değil
- h = dx: her sayısal yöntem d'yi Δ yapıp somut bir sayı veriyor

### Diferansiyel denklemler
- Tanım: bilinmeyeni fonksiyon olan, değişim hızı hakkında bilgi veren denklem
- Okuma/yazma: "şunun değişim hızı, şuna orantılı" → d(şu)/dt = ±k(şu)
  İki alışkanlık: azalıyorsa EKSİ, "orantılı" ise SABİT (k)
- Mertebe = en yüksek kaçıncı türev; (dy/dx)² hâlâ 1. mertebe
- Yön alanı: f(x,y) her noktada eğim; çözüm okları takip eden eğri
- Denge noktası: f = 0 çözümü
- Kararlılık: dy/dx = a(y−c) için a<0 KARARLI, a>0 KARARSIZ
  Kurala güvenme, sayı koyup test et
- İki çözüm eğrisi asla kesişmez (teklik teoremi)
- Ayrılabilir: dy/dx = g(x)·h(y) → ayır, integralle, e üssü al
  Toplama varsa ayrılmaz (x+y), çarpma varsa ayrılır (x·y)

### Sayısal yöntemler
- İleri fark: hata ~h, optimal h ≈ sqrt(eps) ≈ 1e-8
- Merkezi fark: hata ~h², optimal h ≈ eps^(1/3) ≈ 6e-6; 2. dereceye kadar TAM
- Yamuk kuralı: hata ~h², doğrularda TAM; çöküş yok (toplama vs çıkarma)
- Euler: y_yeni = y + h·f(x,y); yerel hata ~h², küresel ~h
- RK4: dört eğim (başta, ortada iki kez, sonda), ağırlık 1-2-2-1, /6
  hata ~h⁴; h yarıya inince hata 16'ya bölünür (ÖLÇÜLDÜ)
- Felaket sadeleşme: yakın sayıların farkı; özdeşlikle kurtarma
  (1−cos h)/h² → 2sin²(h/2)/h²
- Hata U eğrisi: kesme hatası azalır, yuvarlama artar, optimum ortada
- Her sonucu ikinci bir yolla doğrula

### Python / numpy
- Dizi, eleman eleman işlem, np.sin/cos/exp/log (log = ln)
- Fonksiyonu parametre olarak geçirme, lambda, assert
- f-string: :.3e, :.10f, :2d, :<8g
- np.zeros ile önceden ayırma; ODE döngüsünde vektörleştirme YOK
- İşlem önceliği: / ve * soldan sağa — (h*2) parantezi şart
- Python'da örtük çarpma yok: 2(x) → TypeError
- Bilimsel gösterim 1e-5 sadece sayılarla; xe2 diye bir şey yok
- matplotlib: plot/label/legend sırası, "o-" stilleri, savefig önce show sonra

### Fizik bağlantısı
- 1/r² yasası: AKIŞ problemi, küre YÜZEYİ 4πr² belirleyici (hacim değil)
- Kütle korunumu: ρ·v·r² = C
- Logaritmik hâli: (1/ρ)(dρ/dr) + (1/v)(dv/dr) + 2/r = 0
- v sabitken: dρ/dr = −2ρ/r → ρ = A/r²  (üç ayrı yoldan doğrulandı)
- Parker denklemi: (v − cs²/v)·dv/dr = 2cs²/r − GM/r²
  Ayrılabilir; iki tarafın integralleri 13 Ara'da alındı
  Boyutsuz hâlde kapalı çözüm: v² − 2ln v = 4ln r + 2/r + C'
- Kritik nokta: v = cs olduğunda sol taraf sıfır → 0/0 → teklik bozuluyor
- Modelin geçerlilik aralığı: matematik devam eder, fizik durur

## Dosyalar
- module_02/m2_limit.py        limitler, felaket sadeleşme, kararlı yazım
- module_03/m3_turev.py        ileri/merkezi fark, türev tablosu keşfi
- module_04/m4_integral.py     yamuk kuralı, yakınsama taraması
- module_05/m5_euler.py        kahve soğuması, Euler (kendi yazımım)
- module_05/m5_rk4.py          aynı problem RK4 ile
- module_05/m5_cozuculer.py    euler() ve rk4() fonksiyonları + mertebe tablosu
- fikirler.md                  ertelenen konular

## Tekrar bakılacak hatalar
- r artınca 1/r² DÜŞER, artmaz (yön karıştırma)
- Zincir kuralında gereksiz y' ekleme
  kutuda bilinen ifade → türevini hesapla
  bilinmeyen fonksiyon → sembol bırak (dv/dr)
  değişkenin kendisi → 1
- Denklem yazarken EKSİ ve SABİT unutma (azalan süreçler)
- Harf kayması: "neyin neye göre değişimi" diye sor (dρ/dr, dt değil)
- RK4'te k3 YARIM adım (tam adım değil); k2 ile k3 birbirine yakın çıkmalı
- RK4'te döngü içinde T0 değil T kullan (deneme atışları ŞU ANKİ yerden)
- Euler'de h = adım boyu, saat kaç olduğu değil
- Sonlu fark sonucunda kontrol: h→0 gerçek türevi vermeli

## Çalışma protokolü
1. Anlatım (fiziksel benzetmeyle)
2. Kâğıt alıştırması
3. Python'da doğrulama
4. Kapı (kâğıtsız anlatım)
5. Bu dosyayı güncelle + commit

Ders başına TEK kavram. Dört kavramı bir sabaha sıkıştırma (14 Ara dersi).
Kod isteğinde: önce tekniği öğret, sonra ödev ver.