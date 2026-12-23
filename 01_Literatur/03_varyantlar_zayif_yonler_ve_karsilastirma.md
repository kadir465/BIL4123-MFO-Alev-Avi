# Moth-Flame Optimization (MFO) — Karşılaştırmalı Analiz, Zayıf Yönler ve Geliştirilmiş Varyantlar

Bu belge, MFO'nun diğer popüler sürü zekası ve evrimsel algoritmalarla kavramsal farklarını, güncel eleştirel derlemelerde (Sahoo et al., 2023; Zamani, Nadimi-Shahraki & Mirjalili, 2024) tespit edilen zayıf yönlerini ve bu eksiklikleri gideren yüksek atıflı varyantları özetler.

---

## 1. MFO'nun Diğer Popüler Algoritmalarla Kavramsal Karşılaştırması

Ders kapsamında (BIL4123) işlenen diğer klasik algoritmalarla MFO'yu karşılaştırmak sunumda güçlü bir analitik derinlik kazandırır:

| Özellik | MFO (Güve-Alev) | PSO (Parçacık Sürü) | GA (Genetik Alg.) | GWO (Gri Kurt) |
| :--- | :--- | :--- | :--- | :--- |
| **Doğal İlham** | Güvelerin ışığa enine yönelimi (spiral) | Kuş/balık sürü hareketi | Doğal seçilim ve evrim | Gri kurtların hiyerarşik avlanması |
| **Rehber Sayısı** | Başlangıçta $N$ farklı alev $\to$ zamanla $1$'e iner | Tek global en iyi (`gbest`) + kişisel en iyi (`pbest`) | Seçilen ebeveyn kromozomlar | Sabit 3 lider kurt ($\alpha, \beta, \delta$) |
| **Hareket Mekanizması** | Logaritmik spiral ($D \cdot e^{bt} \cos(2\pi t) + F$) | Hız + konum vektör güncellemesi | Çaprazlama ve mutasyon | Liderler etrafında çember daraltma |
| **Keşif $\to$ Sömürü Geçişi** | Adaptif alev sayısı azaltma (`flame_no`) + $r: -1 \to -2$ | Atalet ağırlığı ($w$) azaltma | Mutasyon/seçilim baskısı | $a$ katsayısının $2 \to 0$ azalması |
| **Elitizm** | Doğal ve yerleşik ($F$ matrisi her zaman en iyi $N$ çözümü tutar) | `pbest` / `gbest` hafızası | İsteğe bağlı elit kopyalama | $\alpha, \beta, \delta$ liderleri |
| **Parametre Ayarı** | Çok az ($N, T, b=1$) | $w, c_1, c_2$ ayarı kritik | Çaprazlama, mutasyon oranı vb. | Çok az ($N, T$) |

### MFO'yu Özgün Kılan İki Temel Tasarım Kararı
1. **Çoklu Alev Ataması:** PSO'da tüm sürü tek bir `gbest` noktasına çekildiği için yerel optimuma hızlıca kilitlenme riski yüksektir. MFO'da ise başlangıçta her güve **kendi farklı alevinin** etrafında döner; bu sayede arama uzayının farklı çukurları paralel olarak araştırılır.
2. **Spiralin Alevin Ötesine Geçebilmesi:** $\cos(2\pi t)$ teriminin işaret değiştirmesi sayesinde güveler sadece alev ile kendileri arasında sıkışmaz, alevin etrafını 360° tarar.

---

## 2. Güçlü Yönler ve Literatürde Tespit Edilen Zayıf Yönler

### Güçlü Yönler
* **Basitlik ve Esneklik:** Uygulaması kolay, türev (gradyan) bilgisi gerektirmeyen ("kara kutu") bir yapıya sahiptir.
* **Az Kontrol Parametresi:** Temel olarak yalnızca popülasyon boyutu ($N$), maksimum iterasyon ($T$) ve spiral sabiti ($b=1$) yeterlidir.
* **Yerleşik Elitizm:** Güveler ve eski alevlerin birleştirilip sıralanması sayesinde en iyi çözümler asla kaybedilmez.
* **Düşük/Orta Boyutlu Problemlerde Güçlü Performans:** Çok modlu (*multimodal*) ve kısıtlı mühendislik tasarım problemlerinde yerel optimumlardan kaçınma kabiliyeti iyidir.

### Bilinen Zayıf Yönler (Zamani, Nadimi-Shahraki & Mirjalili, 2024; Sahoo et al., 2023)
* **Erken Yakınsama ve Yerel Optimuma Takılma (*Premature Convergence*):** İterasyonların ortasından itibaren `flame_no` hızla düştüğü için özellikle karmaşık, yüksek boyutlu (*high-dimensional*) çok modlu problemlerde popülasyon çeşitliliği erken tükenebilir.
* **Bireyler Arası Doğrudan Bilgi Paylaşımının Sınırlılığı:** Güveler birbirleriyle doğrudan etkileşmez; yalnızca sıralı alev listesi üzerinden dolaylı iletişim kurarlar.
* **Lineer Azalma Varsayımı:** Hem $r$ yakınsama sabitinin hem de `flame_no` sayısının sabit ve doğrusal azalması her problem topolojisi için optimal geçiş zamanlamasını vermez.
* **Doğal Olarak Sürekli Uzay İçin Tasarlanması:** İkili (*binary*), ayrık (*discrete*) veya çok amaçlı (*multi-objective*) problemler için ek mekanizmalar (transfer fonksiyonları, Pareto sıralaması vb.) gerektirir.

---

## 3. Zayıf Yönleri Gidermek İçin Geliştirilen Yüksek Atıflı Varyantlar

Literatürde standart MFO'nun sınırlarını aşmak üzere geliştirilmiş başlıca kanıtlanmış yaklaşımlar:

### 3.1. Lévy Uçuşlu MFO (LMFO) — *Keşif ve Yerel Optimumdan Kaçış*
* **Kaynak:** Li, Z., Zhou, Y., Zhang, S., & Song, J. (2016). *Lévy-flight moth-flame algorithm for function optimization and engineering design problems*. **Mathematical Problems in Engineering**, 2016, 1423930.
* **DOI:** [10.1155/2016/1423930](https://doi.org/10.1155/2016/1423930)
* **Yenilik:** Spiral güncellemeye ağır kuyruklu rastgele sıçramalar (*Lévy flights*) eklenmiştir. Kısa adımlar yerel aramayı güçlendirirken, nadir uzun sıçramalar güvelerin yerel optimum çukurlarından kurtulmasını sağlar.

### 3.2. Mutasyon Stratejili Geliştirilmiş MFO (EMFO) — *Çeşitlilik Koruma*
* **Kaynak:** Xu, Y., Chen, H., Luo, J., Zhang, Q., Jiao, S., & Zhang, X. (2019). *Enhanced Moth-flame optimizer with mutation strategy for global optimization*. **Information Sciences** (Elsevier), 492, 181–203.
* **DOI:** [10.1016/j.ins.2019.04.022](https://doi.org/10.1016/j.ins.2019.04.022)
* **Yenilik:** Gauss, Cauchy ve Lévy mutasyon operatörlerinin MFO üzerindeki etkileri sistematik biçimde incelenmiş; Gauss mutasyonu ile yerel aramanın, Cauchy/Lévy mutasyonu ile küresel keşfin dengelenmesiyle standart MFO'ya kıyasla belirgin iyileşme elde edilmiştir.

### 3.3. Hibrit Arama Fazlı İyileştirilmiş MFO (IMFO) — *Keşif/Sömürü Dengesi*
* **Kaynak:** Pelusi, D., Mascella, R., Tallini, L., Nayak, J., Naik, B., & Deng, Y. (2020). *An Improved Moth-Flame Optimization algorithm with hybrid search phase*. **Knowledge-Based Systems** (Elsevier), 191, 105277.
* **DOI:** [10.1016/j.knosys.2019.105277](https://doi.org/10.1016/j.knosys.2019.105277)
* **Yenilik:** Keşif ve sömürü fazları arasına yeni bir "hibrit faz" ve uyarlanabilir ağırlık faktörü eklenerek yüksek boyutlu fonksiyonlarda erken yakınsama sorunu azaltılmıştır.

### 3.4. Çok Amaçlı MFO (NS-MFO) — *Pareto Optimizasyonu*
* **Kaynak:** Savsani, V., & Tawhid, M. A. (2017). *Non-dominated sorting moth flame optimization (NS-MFO) for multi-objective problems*. **Engineering Applications of Artificial Intelligence** (Elsevier), 63, 20–32.
* **DOI:** [10.1016/j.engappai.2017.04.018](https://doi.org/10.1016/j.engappai.2017.04.018)
* **Yenilik:** NSGA-II'deki baskın olmayan sıralama (*non-dominated sorting*) ve kalabalık mesafesi (*crowding distance*) mekanizmaları MFO'ya entegre edilerek birbirleriyle çelişen birden fazla amaç fonksiyonunu aynı anda optimize edebilen Pareto tabanlı MFO geliştirilmiştir.

### 3.5. Kaotik MFO (CMFO) ve Hibrit WCMFO
* **Kaotik MFO (Wang et al., 2017, *Neurocomputing*, DOI: [10.1016/j.neucom.2017.04.060](https://doi.org/10.1016/j.neucom.2017.04.060)):** Rastgele sayı üretimi yerine kaotik haritalar (*chaotic maps*) kullanarak popülasyon çeşitliliğini ve erken iterasyon kalitesini artırır.
* **Hibrit WCMFO (Khalilpourazari & Khalilpourazary, 2019, *Soft Computing*, DOI: [10.1007/s00500-017-2894-y](https://doi.org/10.1007/s00500-017-2894-y)):** Water Cycle Algorithm (WCA) ile MFO'nun spiral hareketini birleştirerek kısıtlı mühendislik tasarım problemlerinde yüksek doğruluk sunar.
