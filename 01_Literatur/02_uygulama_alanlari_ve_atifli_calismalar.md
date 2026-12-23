# Moth-Flame Optimization (MFO) — Literatürde Atıf Almış Gerçek Dünya Uygulamaları

Bu belge, MFO algoritmasını gerçek mühendislik, enerji, yapay zeka, tıp, görüntü işleme ve haberleşme problemlerine uygulayan ve literatürde yüksek etki/atıf kazanmış (Elsevier, Springer, IEEE vb. saygın yayınevlerinden) doğrulanmış makaleleri alan bazlı olarak derler.

---

## 1. Enerji ve Güç Sistemleri

### 1.1. Güneş Hücresi (Fotovoltaik) 3-Diyot Modeli Parametre Kestirimi
* **Kaynak:** Allam, D., Yousri, D. A., & Eteiba, M. B. (2016). *Parameters extraction of the three diode model for the multi-crystalline solar cell/module using Moth-Flame Optimization Algorithm*. **Energy Conversion and Management** (Elsevier), 123, 535–548.
* **DOI:** [10.1016/j.enconman.2016.06.052](https://doi.org/10.1016/j.enconman.2016.06.052)
* **Problem:** Çok kristalli güneş panellerinin doğrusal olmayan akım–gerilim ($I$-$V$) karakteristiğini temsil eden 3-diyotlu modelin 9 bilinmeyen fiziksel parametresini deneysel verilerden en düşük hata (RMSE) ile kestirmek.
* **MFO Kullanımı & Sonuç:** Her güve 9 parametrelik bir aday vektör olarak kodlanmıştır. MFO, Flower Pollination Algorithm (FPA) ve Hybrid Evolutionary Algorithm (DE/BBO) gibi yöntemlere kıyasla daha düşük RMSE ve daha kararlı yakınsama sağlamıştır. Enerji literatüründe MFO'nun en çok atıf alan uygulamalarından biridir.

### 1.2. Optimal Güç Akışı (Optimal Power Flow — OPF)
* **Kaynak:** Buch, H., Trivedi, I. N., & Jangir, P. (2017). *Moth flame optimization to solve optimal power flow with non-parametric statistical evaluation validation*. **Cogent Engineering** (Taylor & Francis), 4(1), 1286731.
* **DOI:** [10.1080/23311916.2017.1286731](https://doi.org/10.1080/23311916.2017.1286731)
* **Problem:** Elektrik iletim şebekelerinde (IEEE 30-bara, 57-bara test sistemleri) jeneratör aktif güç çıkışları, bara gerilimleri ve trafo kademelerini ayarlayarak yakıt maliyetini, iletim kayıplarını ve voltaj sapmalarını eşzamanlı kısıtlar altında minimize etmek.
* **MFO Kullanımı & Sonuç:** MFO, parametrik olmayan istatistiksel testlerle (Wilcoxon/Friedman) doğrulanmış; yakıt maliyeti ve güç kaybı azaltımında klasik meta-sezgisellere karşı yüksek rekabetçilik göstermiştir.

---

## 2. Görüntü İşleme ve Bilgisayarlı Görü

### 2.1. Çok Seviyeli Görüntü Eşikleme ve Bölütleme (*Multilevel Image Thresholding*)
* **Kaynak:** Aziz, M. A. E., Ewees, A. A., & Hassanien, A. E. (2017). *Whale Optimization Algorithm and Moth-Flame Optimization for multilevel thresholding image segmentation*. **Expert Systems with Applications** (Elsevier), 83, 242–256.
* **DOI:** [10.1016/j.eswa.2017.04.023](https://doi.org/10.1016/j.eswa.2017.04.023)
* **Problem:** Gri seviye görüntüleri birden fazla anlamlı bölgeye ayırmak için Otsu sınıflar-arası varyans fonksiyonunu maksimize eden optimal eşik değerlerini ($th_1, th_2, \dots, th_k$) bulmak (eşik sayısı arttıkça klasik tarama üstel olarak yavaşlar).
* **MFO Kullanımı & Sonuç:** Güveler aday eşik vektörleri olarak temsil edilmiştir. MFO ve WOA, PSO, FA, CS ve GWO ile PSNR, SSIM ve işlem süresi metriklerinde kıyaslanmış; özellikle yüksek eşik sayılarında MFO üstün görüntü bölütleme kalitesi ve hızlı yakınsama sunmuştur.

---

## 3. Makine Öğrenmesi, Öznitelik Seçimi ve Tıbbi Teşhis

### 3.1. Öznitelik Seçimi (*Feature Selection*)
* **Kaynak:** Zawbaa, H. M., Emary, E., Pârv, B., & Sharawi, M. (2016). *Feature Selection Approach based on Moth-Flame Optimization Algorithm*. **2016 IEEE Congress on Evolutionary Computation (CEC)**, ss. 4612–4617.
* **DOI:** [10.1109/CEC.2016.7744378](https://doi.org/10.1109/CEC.2016.7744378)
* **Problem:** Yüksek boyutlu veri setlerinde sınıflandırma doğruluğunu koruyarak (veya artırarak) gereksiz/gürültülü öznitelikleri elemek — $2^D$ büyüklüğünde kombinatoryal bir arama problemidir.
* **MFO Kullanımı & Sonuç:** Sürekli MFO uzayı eşikleme/transfer yaklaşımıyla öznitelik alt kümelerine eşlenmiş, k-NN sınıflandırıcısı ile UCI veri setleri üzerinde test edilmiştir. GA ve PSO'ya kıyasla daha az öznitelik seçerek daha yüksek sınıflandırma doğruluğu elde etmiştir.

### 3.2. Tıbbi Teşhis İçin Çekirdek Aşırı Öğrenme Makinesi (KELM) Optimizasyonu
* **Kaynak:** Wang, M., Chen, H., Yang, B., Zhao, X., Hu, L., Cai, Z., Huang, H., & Tong, C. (2017). *Toward an optimal kernel extreme learning machine using a chaotic moth-flame optimization strategy with applications in medical diagnoses*. **Neurocomputing** (Elsevier), 267, 69–84.
* **DOI:** [10.1016/j.neucom.2017.04.060](https://doi.org/10.1016/j.neucom.2017.04.060)
* **Problem:** Tıbbi teşhis veri setlerinde (meme kanseri, Parkinson hastalığı vb.) *Kernel Extreme Learning Machine (KELM)* modelinin hem hiperparametrelerini ($C, \gamma$) hem de en bilgilendirici öznitelik alt kümesini eşzamanlı optimize etmek.
* **MFO Kullanımı & Sonuç:** Kaotik haritalarla güçlendirilmiş MFO (CMFO), KELM parametre ayarlaması ve öznitelik seçiminde kullanılmış; standart MFO, PSO ve GA tabanlı modellere göre daha yüksek teşhis doğruluğu ve kararlılık göstermiştir.

---

## 4. Mekanik ve Yapısal Mühendislik Tasarımı

### 4.1. Deniz Pervanesi Tasarımı ve Klasik Kısıtlı Mekanik Problemler
* **Kaynak:** Mirjalili, S. (2015). *Moth-flame optimization algorithm: A novel nature-inspired heuristic paradigm*. **Knowledge-Based Systems**, 89, 228–249.
* **DOI:** [10.1016/j.knosys.2015.07.006](https://doi.org/10.1016/j.knosys.2015.07.006)
* **Problem:** Gemi/deniz pervanesi tasarımında pervane kanat geometrisi, devir ve kavitasyon kısıtları altında itme verimliliğini maksimize etmek; ek olarak kaynaklı kiriş (*welded beam*), basınçlı kap (*pressure vessel*), çekme/basma yayı (*tension/compression spring*) ve 3 çubuklu kafes (*3-bar truss*) tasarım maliyetlerini minimize etmek.
* **Sonuç:** MFO, karmaşık doğrusal olmayan mühendislik kısıtlarını ceza fonksiyonlarıyla etkin biçimde yöneterek rekabetçi ve uygulanabilir tasarımlar üretmiştir.

### 4.2. Kısıtlı Mühendislik Optimizasyonu İçin Hibrit WCMFO
* **Kaynak:** Khalilpourazari, S., & Khalilpourazary, S. (2019). *An efficient hybrid algorithm based on Water Cycle and Moth-Flame Optimization algorithms for solving numerical and constrained engineering optimization problems*. **Soft Computing** (Springer), 23(5), 1699–1722.
* **DOI:** [10.1007/s00500-017-2894-y](https://doi.org/10.1007/s00500-017-2894-y)
* **Problem:** Çok sayıda doğrusal olmayan eşitsizlik kısıtına sahip karmaşık mekanik tasarım problemlerini (hız düşürücü, dişli kutusu, basınçlı kap, yay vb.) yüksek hassasiyetle çözmek.
* **MFO Kullanımı & Sonuç:** Su Döngüsü Algoritması'nın (WCA) akış mekanizması ile MFO'nun logaritmik spiral güncelleme hareketi birleştirilmiş (WCMFO); hem yakınsama hızı hem de nihai çözüm kalitesinde standart WCA ve MFO'yu belirgin şekilde geride bırakmıştır.

---

## 5. Kontrol Mühendisliği ve Kablosuz Sensör Ağları (WSN / IoT)

### 5.1. Aktif Manyetik Rulman Sistemi İçin Bulanık-PID Kontrolör Optimizasyonu
* **Kaynak:** Dhyani, A., Panda, M. K., & Jha, B. (2018). *Moth-Flame Optimization-Based Fuzzy-PID Controller for Optimal Control of Active Magnetic Bearing System*. **Iranian Journal of Science and Technology, Transactions of Electrical Engineering** (Springer), 42, 451–463.
* **DOI:** [10.1007/s40998-018-0077-1](https://doi.org/10.1007/s40998-018-0077-1)
* **Problem:** Doğal olarak kararsız ve doğrusal olmayan aktif manyetik rulman (AMB) sisteminde Bulanık-PID (Fuzzy-PID) kontrolörün kazanç parametrelerini optimize ederek aşımı (*overshoot*), yerleşme süresini (*settling time*) ve ITAE hata ölçütünü en aza indirmek.
* **Sonuç:** MFO ile ayarlanan Fuzzy-PID, geleneksel PID ve diğer optimizasyon yöntemlerine kıyasla daha hızlı kararlılık ve daha düşük geçici durum hatası sağlamıştır.

### 5.2. Kablosuz Sensör Ağlarında (WSN) Kümeleme ve Enerji-Etkin Yönlendirme
* **Kaynak 1 (Springer):** Mittal, N. (2019). *Moth Flame Optimization Based Energy Efficient Stable Clustered Routing Approach for Wireless Sensor Networks*. **Wireless Personal Communications**, 104, 677–694.
  * **DOI:** [10.1007/s11277-018-6043-4](https://doi.org/10.1007/s11277-018-6043-4)
* **Kaynak 2 (Elsevier):** Kotary, D. K., & Nanda, S. J. (2020). *Distributed robust data clustering in wireless sensor networks using diffusion moth flame optimization*. **Engineering Applications of Artificial Intelligence**, 87, 103342.
  * **DOI:** [10.1016/j.engappai.2019.103342](https://doi.org/10.1016/j.engappai.2019.103342)
* **Problem:** Sınırlı bataryaya sahip sensör düğümleri arasında optimal küme başı (*cluster head*) seçimi ve veri kümelemesi yaparak ağ ömrünü (*network lifetime*) uzatmak.
* **Sonuç:** MFO tabanlı yaklaşımlar enerji tüketimini düğümler arasında dengeli dağıtarak klasik LEACH ve PSO tabanlı protokollere göre ağ ömründe belirgin artış sağlamıştır.

---

## Sunum İçin Hızlı Özet Tablosu

| Alan | Temsili Atıflı Makale | Çözülen Gerçek Problem |
| :--- | :--- | :--- |
| **Yenilenebilir Enerji** | Allam et al. (2016), *Energy Convers. Manag.* | 3-diyotlu güneş hücresi parametre kestirimi |
| **Güç Sistemleri** | Buch, Trivedi & Jangir (2017), *Cogent Eng.* | Optimal Güç Akışı (OPF) yakıt/kayıp minimizasyonu |
| **Görüntü İşleme** | Aziz, Ewees & Hassanien (2017), *Expert Syst. Appl.* | Çok seviyeli görüntü eşikleme (Otsu) |
| **Makine Öğrenmesi** | Zawbaa et al. (2016), *IEEE CEC* | Yüksek boyutlu veri için öznitelik seçimi |
| **Tıbbi Teşhis (YZ)** | Wang, Chen et al. (2017), *Neurocomputing* | Kaotik MFO + KELM ile hastalık teşhisi |
| **Mekanik Tasarım** | Mirjalili (2015) & Khalilpourazari (2019) | Deniz pervanesi, kiriş, basınçlı kap, yay tasarımı |
| **Kontrol Sistemleri** | Dhyani, Panda & Jha (2018), *IJST-TEE* | Aktif manyetik rulman için Fuzzy-PID kazanç ayarı |
| **Sensör Ağları (WSN)** | Mittal (2019) & Kotary & Nanda (2020) | Enerji-etkin kümeleme ve ağ ömrü uzatma |
