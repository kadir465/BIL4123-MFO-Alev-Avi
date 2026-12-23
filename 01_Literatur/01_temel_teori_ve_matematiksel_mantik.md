# Moth-Flame Optimization (MFO) — Temel Teori, Matematiksel Mantık ve Derleme Kaynakları

Bu belge, **BIL4123 2. Proje** kapsamında **Moth-Flame Optimization (Güve-Alev Optimizasyonu, MFO)** algoritmasının biyolojik temelini, matematiksel formülasyonunu, işleyiş mantığını ve algoritmayı inceleyen temel akademik kaynakları özetler.

---

## 1. Kurucu Çalışma (Temel Kaynak)

* **Yazar:** Seyedali Mirjalili (2015)
* **Başlık:** *Moth-flame optimization algorithm: A novel nature-inspired heuristic paradigm*
* **Dergi:** *Knowledge-Based Systems* (Elsevier), Cilt 89, ss. 228–249
* **DOI:** [https://doi.org/10.1016/j.knosys.2015.07.006](https://doi.org/10.1016/j.knosys.2015.07.006)
* **Önemi:** MFO algoritmasını literatüre kazandıran orijinal çalışmadır. Popülasyon tabanlı sürü zekası (*swarm intelligence*) meta-sezgiselleri arasında en yüksek atıf alan temel makalelerden biridir.
* **Deneysel Kapsam:** Makalede MFO, 29 adet standart kıyaslama (*benchmark*) fonksiyonu (unimodal, multimodal, sabit boyutlu multimodal) ve 7 gerçek mühendislik tasarım problemi (özellikle **deniz pervanesi tasarımı — marine propeller design**) üzerinde PSO, GSA, BA, FPA, SMS, FA ve GA gibi popüler algoritmalarla karşılaştırılmıştır.

---

## 2. Biyolojik İlham: Enine Yönelim (*Transverse Orientation*)

Güveler (*moths*), doğada gece uçuşu sırasında uzun mesafeleri düz bir çizgi boyunca kat edebilmek için **Enine Yönelim (*Transverse Orientation*)** adı verilen bir navigasyon mekanizması kullanır:

1. **Uzak Işık Kaynağı (Ay) — Düz Çizgide Uçuş:**
   * Ay, güveye göre çok uzakta olduğundan gelen ışık ışınları pratikte birbirine paraleldir.
   * Güve, Ay'a karşı **sabit bir açı ($\alpha$)** koruyarak uçtuğunda doğrusal bir rota izler.
2. **Yakın Yapay Işık Kaynağı (Mum / Alev / Lamba) — Ölümcül Spiral Tuzak:**
   * Yapay ışık kaynakları güveye çok yakın olduğu için ışık ışınları paralel değil, **radyal** (merkezden dışa doğru) yayılır.
   * Güve içgüdüsel olarak aynı sabit açıyı korumaya çalışır; ancak her ileri adımında ışığa göre açısı değiştiği için sürekli içe doğru kıvrılır.
   * Sonuç olarak güve, alevin etrafında giderek daralan bir **logaritmik spiral** yörünge çizer ve sonunda ışığa yakınsar.

> **Algoritmik Ana Fikir:** Mirjalili (2015), doğada güve için bir "tuzak" olan bu spiral yaklaşma davranışını, optimizasyon uzayında en iyi çözümlerin (alevlerin) etrafını sistematik biçimde taramak ve yakınsamak için güçlü bir matematiksel modele dönüştürmüştür.

---

## 3. Doğal Terminoloji $\leftrightarrow$ Algoritma Parametreleri Eşleştirmesi

| Doğal Süreçteki Kavram | Algoritmadaki Karşılığı | Sembol / Boyut | Görevi |
| :--- | :--- | :---: | :--- |
| **Güveler (Moths)** | Arama uzayında hareket eden aday çözümler | $M$ ($n \times d$) | Problem değişkenlerini (konum vektörlerini) taşır |
| **Alevler (Flames)** | Şu ana kadar bulunan en iyi çözümler (bayraklar / elitler) | $F$ ($n \times d$) | Güvelere rehberlik eden referans konumlar; en iyi çözümün kaybolmasını engeller |
| **Güve konumu kalitesi** | Güvelerin amaç fonksiyonu (uygunluk / fitness) değerleri | $OM$ ($n \times 1$) | Her güvenin çözüm başarısını ölçer |
| **Alev konumu kalitesi** | Alevlerin amaç fonksiyonu (uygunluk / fitness) değerleri | $OF$ ($n \times 1$) | Alevlerin iyiden kötüye sıralanmasını sağlar |
| **Güve sürüsü büyüklüğü** | Popülasyon boyutu (arama ajanı sayısı) | $n$ (veya $N$) | Arama uzayındaki paralel çözüm sayısı |
| **Uçuş ortamı eksenleri** | Karar değişkeni (problem) boyutu | $d$ | Optimize edilen parametre sayısı |
| **Spiral sıkılığı** | Logaritmik spiral şekil sabiti | $b$ (genellikle $b = 1$) | Spiral eğrisinin açılma/kıvrılma geometrisini belirler |
| **Aleve yakınlık / konum** | Spiral üzerinde rastgele konum parametresi | $t \in [r, 1]$ | $t = -1$: aleve en yakın; $t = 1$: alevden en uzak konum |
| **İterasyonla daralma** | Yakınsama sabiti (lineer azalan alt sınır) | $r \in [-2, -1]$ | İterasyon ilerledikçe $t$'nin daha dar/yakın aralığa odaklanmasını sağlar |
| **Kalan ışık kaynakları** | Adaptif aktif alev sayısı | $\text{flame\_no}$ | Başlangıçta $N$ (keşif), sonunda $1$ (en iyi alev etrafında sömürü) |

---

## 4. Matematiksel Model ve İşleyiş Mantığı

### 4.1. Üçlü Fonksiyonel Çerçeve: $MFO = (I, P, T)$
Mirjalili (2015), algoritmayı genel bir üçlü yapı olarak tanımlar:
* **$I$ (Initialization):** Rastgele başlangıç güve popülasyonu oluşturur ve uygunluklarını hesaplar: $I: \emptyset \rightarrow \{M, OM\}$.
* **$P$ (Population Update / Ana Döngü):** Güveleri spiral mekanizmasıyla arama uzayında hareket ettirir ve alevleri günceller: $P: M \rightarrow M$.
* **$T$ (Termination):** Durma koşulunu kontrol eder (genellikle maksimum iterasyon $T_{\max}$): $T: M \rightarrow \{\text{true}, \text{false}\}$.

### 4.2. Matris Gösterimi
$n$ adet güve ve $d$ boyutlu bir optimizasyon problemi için güve konum matrisi $M$ ve uygunluk vektörü $OM$:

$$
M = \begin{bmatrix}
m_{1,1} & m_{1,2} & \cdots & m_{1,d} \\
m_{2,1} & m_{2,2} & \cdots & m_{2,d} \\
\vdots & \vdots & \ddots & \vdots \\
m_{n,1} & m_{n,2} & \cdots & m_{n,d}
\end{bmatrix}, \qquad
OM = \begin{bmatrix}
OM_1 \\
OM_2 \\
\vdots \\
OM_n
\end{bmatrix}
$$

Alevler ($F$) ve uygunlukları ($OF$) da aynı $n \times d$ ve $n \times 1$ boyutlarına sahiptir. **Kritik fark şudur:** Güveler arama uzayında aktif olarak uçan gerçek arama ajanlarıdır; alevler ise güvelerin o ana kadar bulduğu en iyi konumlara dikilmiş "bayraklar" gibidir. Her güve kendi alevinin etrafında arama yapar ve daha iyi bir konum bulduğunda alevler güncellenir.

### 4.3. Başlatma ($I$)
Her $i \in \{1, \dots, n\}$ ve $j \in \{1, \dots, d\}$ için:

$$
M(i, j) = (ub_j - lb_j) \cdot \text{rand}() + lb_j
$$

Burada $lb_j$ ve $ub_j$, $j$. karar değişkeninin alt ve üst sınırlarıdır.

### 4.4. Logaritmik Spiral Güncelleme Denklemi ($P$)
Her güve $M_i$, atandığı alev $F_j$ etrafında logaritmik spiral izleyerek konumunu günceller:

$$
M_i = S(M_i, F_j)
$$

$$
S(M_i, F_j) = D_i \cdot e^{b t} \cdot \cos(2\pi t) + F_j
$$

Burada:
* **$D_i = |F_j - M_i|$:** $i$. güve ile $j$. alev arasındaki (boyut bazlı) mesafe.
* **$b$:** Logaritmik spiralin şeklini belirleyen sabit (standart MFO'da $b = 1$).
* **$t$:** $[r, 1]$ aralığında düzgün dağılımlı rastgele sayı ($t = (r - 1) \cdot \text{rand}() + 1$).
* **$r$ (Yakınsama Sabiti):** İterasyon sayısı $l$ arttıkça $-1$'den $-2$'ye doğru lineer azalır:

$$
r = -1 + l \cdot \left( \frac{-1}{T_{\max}} \right)
$$

> **Neden Logaritmik Spiral?**
> Mirjalili (2015), seçilecek spiral fonksiyonunun 3 koşulu sağlamasını şart koşar:
> 1. Spiralin başlangıç noktası güve ($M_i$) olmalıdır.
> 2. Spiralin bitiş noktası alevin konumu ($F_j$) olmalıdır.
> 3. Spiralin salınım genliği arama uzayının sınırlarını aşmamalıdır.
>
> Ayrıca $\cos(2\pi t)$ terimi, güvenin yalnızca alev ile kendisi arasındaki bölgede değil, **alevin öbür tarafında** da konumlanabilmesini sağlayarak yerel aramayı (exploitation) ve çevre taramayı (exploration) aynı denklemde birleştirir.

### 4.5. Keşif $\rightarrow$ Sömürü Dengesi: Adaptif Alev Sayısı Azaltma
Eğer $n$ güvenin tamamı $n$ farklı alevin etrafında sonuna kadar dönerse, algoritmanın en iyi çözüme odaklanma (sömürü / *exploitation*) gücü zayıflar. Bunu çözmek için MFO'da aktif alev sayısı iterasyon boyunca lineer olarak azaltılır:

$$
\text{flame\_no} = \text{round}\!\left( N - l \cdot \frac{N - 1}{T_{\max}} \right)
$$

* **İlk iterasyonlarda ($l \approx 1$):** $\text{flame\_no} \approx N$. Her güve kendi farklı alevinin etrafında arar $\rightarrow$ yüksek **keşif (exploration)**, yerel optimumlardan kaçınma.
* **Orta ve son iterasyonlarda ($l \to T_{\max}$):** $\text{flame\_no} \to 1$. İndeksi $\text{flame\_no}$'dan büyük olan güveler ($i > \text{flame\_no}$), aktif olan son en iyi alev olan $F_{\text{flame\_no}}$ etrafında güncellenir. Son aşamada tüm güveler en iyi tek alev ($F_1$) etrafında yoğunlaşır $\rightarrow$ yüksek **sömürü (exploitation)**.

### 4.6. Alevlerin Güncellenmesi (Elitizm)
* 1. iterasyonda güveler uygunluklarına göre sıralanır ve doğrudan ilk alevler ($F$) olur.
* Sonraki her iterasyonda **yeni güveler ($M_{t}$)** ile **bir önceki iterasyonun alevleri ($F_{t-1}$)** birleştirilir ($2N$ çözüm), uygunluk değerlerine göre sıralanır ve **en iyi $N$ çözüm** yeni alevler ($F_t$) olarak saklanır. Bu mekanizma **elitizmi** garanti eder; en iyi çözüm hiçbir zaman kaybolmaz.

---

## 5. Adım Adım Sözde Kod (Pseudocode) ve Zaman Karmaşıklığı

```text
Başla
  Güve popülasyonunu (M) alt/üst sınırlar içinde rastgele başlat
  İterasyon sayacı l = 1
  While (l <= T_max):
      flame_no = round(N - l * (N - 1) / T_max)
      Her güve M_i için:
          Sınır kontrolü yap ve uygunluk değerini OM_i = f(M_i) hesapla
      If l == 1:
          F = sort(M),  OF = sort(OM)
      Else:
          Önceki alevler F ve güncel güveler M'yi birleştir (2N çözüm)
          Uygunluğa göre sırala ve en iyi N çözümü yeni F, OF olarak al
      Yakınsama sabitini güncelle: r = -1 + l * (-1 / T_max)
      Her güve i = 1..N için:
          Her boyut j = 1..d için:
              t = (r - 1) * rand() + 1
              If i <= flame_no:
                  D = |F(i, j) - M(i, j)|
                  M(i, j) = D * exp(b * t) * cos(2 * pi * t) + F(i, j)
              Else:
                  D = |F(flame_no, j) - M(i, j)|
                  M(i, j) = D * exp(b * t) * cos(2 * pi * t) + F(flame_no, j)
      l = l + 1
  En iyi alevi (F_1) ve uygunluk değerini (OF_1) döndür
Bitir
```

### Zaman Karmaşıklığı (Mirjalili, 2015)
* Her iterasyonda sıralama (Quicksort en kötü durum $O(n^2)$, ortalama $O(n \log n)$) ve $n$ güvenin $d$ boyutta güncellenmesi ($O(nd)$) yapılır.
* $T$ iterasyon boyunca toplam karmaşıklık:
  * En kötü durum (Quicksort ile): **$O(T(n^2 + nd))$**
  * Ortalama durum (MergeSort / Quicksort ort.): **$O(T(n \log n + nd))$**

---

## 6. MFO Hakkında Kapsamlı Bilgi Sunan Temel Derleme (Survey) Makaleleri

Sunumda hem güncel literatür hakimiyeti göstermek hem de algoritmanın 2015'ten günümüze evrimini özetlemek için en yüksek otoriteye sahip 3 kapsamlı derleme çalışması:

1. **Shehab, M., Abualigah, L., Al Hamad, H. A., Alabool, H., Alshinwan, M., & Khasawneh, A. M. (2020).**
   * *Başlık:* Moth–flame optimization algorithm: variants and applications.
   * *Dergi:* *Neural Computing and Applications* (Springer), 32(14), 9859–9884.
   * *DOI:* [10.1007/s00521-019-04570-6](https://doi.org/10.1007/s00521-019-04570-6)
   * *Katkısı:* MFO'nun ilk 5 yılındaki tüm modifiye, hibrit ve ikili (binary) varyantlarını sınıflandırır; mühendislik, medikal, görüntü işleme ve güç sistemleri uygulamalarını sistematik bir taksonomiyle özetler.

2. **Sahoo, S. K., Saha, A. K., Ezugwu, A. E., Agushaka, J. O., Abuhaija, B., Alsoud, A. R., & Abualigah, L. (2023).** *(Online first: 2022)*
   * *Başlık:* Moth Flame Optimization: Theory, Modifications, Hybridizations, and Applications.
   * *Dergi:* *Archives of Computational Methods in Engineering* (Springer), 30, 391–426.
   * *DOI:* [10.1007/s11831-022-09801-z](https://doi.org/10.1007/s11831-022-09801-z)
   * *Katkısı:* MFO'nun teorik temelini, arama denklemlerinin iyileştirilmesini, hibrit yaklaşımları (GA, PSO, DE, SA vb. ile) ve çok amaçlı uygulamalarını en geniş perspektifle derleyen referans makaledir.

3. **Zamani, H., Nadimi-Shahraki, M. H., Mirjalili, S., Soleimanian Gharehchopogh, F., & Oliva, D. (2024).** *(Accepted: 2023)*
   * *Başlık:* A Critical Review of Moth-Flame Optimization Algorithm and Its Variants: Structural Reviewing, Performance Evaluation, and Statistical Analysis.
   * *Dergi:* *Archives of Computational Methods in Engineering* (Springer).
   * *DOI:* [10.1007/s11831-023-10037-8](https://doi.org/10.1007/s11831-023-10037-8)
   * *Katkısı:* Algoritmanın yaratıcısı **Seyedali Mirjalili'nin bizzat ortak yazar olduğu** en güncel ve eleştirel derlemedir. MFO varyantlarını sadece listelemekle kalmaz, yapısal eksiklikleri (çeşitlilik kaybı, yerel optimuma takılma, dengesiz keşif/sömürü) istatistiksel testlerle analiz eder.
