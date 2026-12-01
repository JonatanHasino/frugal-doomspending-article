---
title: "Nabung Ekstrem atau Healing Dulu? Pemodelan Regresi Logistik dan Analisis Sentimen Non-Parametrik terhadap Wacana Frugal Living vs. Doom Spending di Threads"
subtitle: "Artikel Ilmiah — UAS Ganjil 2026/2027"
author: "Kelompok 4 — AI (Aldo Intelligence) — Kelas 3TIMA"
members: "Jonatan (2532035); Kevin Li (2532042); Vincent Yongky (2532039); Aldo Kristian (2532015)"
course: "Statistika dan Probabilitas"
lecturer: "Joni Bastian, S.Kom."
program: "Teknologi Informasi"
institution: "Universitas Internasional Batam"
date: "Desember 2026"
running_head: "Frugal Living vs. Doom Spending di Threads"
doc_type: "ARTIKEL ILMIAH — UAS STATISTIKA DAN PROBABILITAS"
---

## Abstrak

Polarisasi perilaku keuangan generasi produktif Indonesia di media sosial semakin menguat antara disiplin penghematan (*frugal living*) dan konsumsi impulsif berbasis tekanan psikologis (*doom spending*). Penelitian ini menganalisis distribusi interaksi, asosiasi topik–sentimen, perbedaan intensitas diskusi, serta determinan *engagement* pada 3.171 unggahan Threads (Doom Spending 2.065 [65,12%]; Frugal Living 1.106 [34,88%]). Data dikumpulkan melalui *scraping* dan dianalisis dengan Chi-Square, ANOVA satu arah versus Kruskal–Wallis, korelasi Pearson/Spearman, regresi linear sederhana dan berganda, serta regresi logistik. Distribusi interaksi sangat menceng kanan (likes g₁ = 42,161; *excess kurtosis* = 2.000,401; p < 0,001); 20% unggahan teratas menguasai 99,52% likes (Gini = 0,9869). Topik dan sentimen berasosiasi signifikan (χ²(2) = 42,9256; p = 4,77 × 10⁻¹⁰; Cramér's V = 0,1163), dengan Doom Spending lebih negatif (z = +5,276) dan Frugal Living lebih positif (z = +4,887). ANOVA menunjukkan perbedaan mean *log engagement* antar-kuadran (F(3, 1.101) = 9,226; p < 0,001; η² = 0,0245), tetapi asumsi homogenitas dan normalitas tidak terpenuhi; Kruskal–Wallis (H(3) = 39,174; p < 0,001) dan Dunn's *test* mengonfirmasi keunggulan kuadran Frugal (pBonf ≤ 0,0109). Regresi linear berganda (R² = 0,0898; adjusted R² = 0,0883) menunjukkan topik Doom Spending (β = −0,446), media (β = 0,944), dan panjang teks (β = 0,013) berpengaruh signifikan, sedangkan sentimen negatif tidak. Regresi logistik (AUC = 0,6775) dan uji sensitivitas memperkuat temuan bahwa format konten dan nilai guna praktis lebih menentukan *engagement* daripada valensi emosi.

**Kata kunci:** frugal living, doom spending, regresi logistik biner, analisis sentimen non-parametrik, Kruskal–Wallis, Pareto, Threads.

## Abstract

Financial polarisation among Indonesian productive-age social-media users has intensified between strict saving discipline (*frugal living*) and psychologically driven impulsive consumption (*doom spending*). This study examines interaction distributions, topic–sentiment association, and engagement determinants in 3,171 Threads posts (Doom Spending 2,065 [65.12%]; Frugal Living 1,106 [34.88%]). Data were collected through scraping and analysed with Chi-Square, one-way ANOVA versus Kruskal–Wallis, Pearson/Spearman correlation, simple and multiple linear regression, and logistic regression. Interactions are right-skewed (likes g₁ = 42.161; excess kurtosis = 2,000.401; p < 0.001); the top 20% of posts account for 99.52% of likes (Gini = 0.9869). Topic and sentiment are associated (χ²(2) = 42.9256; p = 4.77 × 10⁻¹⁰; Cramér's V = 0.1163), with Doom Spending more negative (z = +5.276) and Frugal Living more positive (z = +4.887). ANOVA indicates differences in mean log engagement across quadrants (F(3, 1,101) = 9.226; p < 0.001; η² = 0.0245), but homogeneity and normality assumptions are violated; Kruskal–Wallis (H(3) = 39.174; p < 0.001) and Dunn's test confirm the advantage of Frugal quadrants (pBonf ≤ 0.0109). Multiple linear regression (R² = 0.0898; adjusted R² = 0.0883) shows significant effects of Doom Spending (β = −0.446), media (β = 0.944), and text length (β = 0.013), whereas negative sentiment is not significant. Logistic regression (AUC = 0.6775) and sensitivity analyses reinforce that content format and practical utility matter more than emotional valence.

**Keywords:** frugal living, doom spending, binary logistic regression, non-parametric sentiment analysis, Kruskal–Wallis, Pareto, Threads.

<!-- PAGEBREAK -->

## 1. Pendahuluan (Introduction)

### 1.1 Latar Belakang dan Konteks Permasalahan

Tekanan kenaikan biaya hidup, volatilitas pasar kerja, serta beban finansial antargenerasi (*sandwich generation*) menempatkan generasi muda dan kelas menengah Indonesia pada persimpangan perilaku ekonomi yang tajam. Di media sosial, ketegangan ini terartikulasi dalam dua kutub gaya hidup keuangan: *frugal living* dan *doom spending*. *Frugal living* merujuk pada praktik pengelolaan konsumsi secara sadar, terukur, dan hemat guna membangun bantalan dana darurat maupun kebebasan finansial jangka panjang. Sebaliknya, *doom spending* menggambarkan perilaku pengeluaran impulsif—baik melalui pemanfaatan kredit instan (*Buy Now, Pay Later*/BNPL) maupun pengeluaran gaya hidup (*healing*, *staycation*, dan *self-reward*)—sebagai respons psikologis terhadap kelelahan mental (*burnout*) dan pesimisme atas masa depan ekonomi.

Secara teoritis, kedua kutub tersebut dapat dibaca sebagai dua strategi pengelolaan ketidakpastian. *Prospect theory* menunjukkan bahwa individu tidak menilai hasil ekonomi secara absolut, melainkan relatif terhadap titik acuan, dan cenderung lebih sensitif terhadap kerugian daripada keuntungan (Kahneman & Tversky, 1979). Dalam kerangka *present bias*, konsumsi hari ini memberi ganjaran yang lebih konkret daripada manfaat menabung yang baru terasa bertahun-tahun kemudian (O'Donoghue & Rabin, 1999). *Frugal living* berupaya mengatasi bias tersebut melalui kontrol anggaran, penundaan kepuasan, dan komitmen sosial yang dipamerkan di ruang publik. Sebaliknya, *doom spending* muncul ketika ketidakpastian jangka panjang dipersepsikan terlalu tinggi sehingga individu memilih *instant gratification*; layanan PayLater mempermudah pilihan itu karena meminimalkan rasa sakit psikologis saat membayar (*pain of paying*) (Prelec & Loewenstein, 1998). Rendahnya literasi keuangan dapat memperkuat pola ini (Lusardi & Mitchell, 2014).

Platform percakapan berbasis teks Threads menjadi ruang publik digital yang memperlihatkan dialektika keduanya secara telanjang. Pada data empiris yang dihimpun, percakapan di klaster *doom spending* didominasi keluhan akumulasi tagihan SPayLater dan SPinjam, dilema moral-religius mengenai riba pada kredit darurat, hingga reaksi emosional terhadap konten *healing* mewah di tengah keterbatasan uang belanja. Sementara itu, percakapan di klaster *frugal living* memuat kisah pencapaian tabungan Rp100 juta dari gaji Rp2 juta, audit rincian anggaran rumah tangga secara terbuka, sindiran terhadap *frugal living* ekstrem yang dianggap pelit/membebani teman, hingga satire mengenai portofolio saham domestik (IHSG) yang anjlok. Kontras ini menjadikan Threads konteks yang kaya untuk menguji apakah atensi publik digerakkan oleh valensi emosi, oleh nilai guna praktis, atau oleh format penyajian konten.

### 1.2 Rumusan Masalah dan Hipotesis Penelitian

Meskipun dikotomi *frugal living* dan *doom spending* marak diperbincangkan secara populer, studi kuantitatif yang menguji secara ketat distribusi atensi, struktur sentimen, pemicu diskusi, serta prediktor viralitasnya masih terbatas. Penelitian ini merumuskan empat pertanyaan riset:

1. **RQ1:** Bagaimana pola distribusi interaksi (likes, replies, total engagement), tingkat pelanggaran normalitas, proporsi outlier, dan ketimpangan Pareto 80/20 pada wacana *frugal living* dan *doom spending* di Threads?
2. **RQ2:** Apakah terdapat asosiasi signifikan secara statistik—dan seberapa besar ukuran efeknya—antara kategori topik gaya hidup keuangan dengan polaritas sentimen warganet?
3. **RQ3:** Kuadran kombinasi topik–sentimen manakah (Frugal–Positif, Frugal–Negatif, Doom–Positif, Doom–Negatif) yang secara signifikan paling memicu diskusi (*replies*)?
4. **RQ4:** Bagaimana pengaruh kategori topik, polaritas sentimen, panjang teks, dan keberadaan media visual terhadap peluang sebuah unggahan mencapai tingkat interaksi tinggi (*high-engagement*/*viral tier*)?

Pasangan hipotesis nol (H0) dan alternatif (H1) yang diuji mencakup:

- **H0a/H1a (distribusi):** H0a: metrik interaksi berdistribusi normal dan ketimpangan tidak melebihi Pareto 80/20; H1a: metrik tidak normal, menceng kanan, dan ketimpangan setara atau melebihi Pareto 80/20.
- **H0b/H1b (Chi-Square):** H0b: tidak ada asosiasi antara kategori topik dan polaritas sentimen; H1b: terdapat asosiasi (p < 0,05).
- **H0c/H1c (replies):** H0c: tidak ada perbedaan distribusi jumlah *replies* di antara empat kuadran topik–sentimen; H1c: terdapat perbedaan (Kruskal–Wallis, p < 0,05).
- **H0d/H1d (ANOVA):** H0d: μ Frugal–Positif = μ Frugal–Negatif = μ Doom–Positif = μ Doom–Negatif pada *log engagement*; H1d: minimal satu rata-rata berbeda (ANOVA, p < 0,05).
- **H0e/H1e (korelasi):** H0e: tidak ada korelasi antara panjang teks dan *log engagement*; H1e: terdapat korelasi positif (Pearson/Spearman, p < 0,05).
- **H0f/H1f (regresi linear berganda):** H0f: koefisien topik, sentimen, panjang teks, dan media secara simultan sama dengan nol; H1f: minimal satu koefisien berbeda dari nol (p < 0,05).
- **H0g/H1g (regresi logistik):** H0g: tidak ada pengaruh prediktor terhadap *odds* unggahan mencapai kuartil interaksi teratas (Y = 1); H1g: minimal satu prediktor berpengaruh (p < 0,05).

### 1.3 Tujuan dan Signifikansi Penelitian

Penelitian ini bertujuan menerapkan kerangka statistika bertingkat yang kebal terhadap pelanggaran asumsi normalitas untuk memetakan dinamika wacana keuangan digital di Threads. Secara teoritis, hasil studi ini menguji relevansi *negativity bias*, teori perbandingan sosial, dan ekonomi atensi pada ekosistem percakapan berbasis teks di Indonesia. Secara metodologis, studi ini membandingkan ANOVA dengan Kruskal–Wallis, korelasi Pearson/Spearman, regresi linear sederhana dan berganda, serta regresi logistik untuk menunjukkan bagaimana ukuran efek dan uji asumsi dapat digunakan secara komplementer. Secara praktis, hasil pemodelan memberi panduan berbasis data bagi regulator (OJK), praktisi edukasi literasi finansial, dan kreator konten mengenai arsitektur pesan yang efektif memicu keterlibatan publik tanpa mengeksploitasi kecemasan finansial.

### 1.4 Ruang Lingkup, Batasan, dan Tesis Utama

Analisis mencakup 3.171 unggahan bersih berbahasa Indonesia (gabungan utas induk dan balasan publik) hasil *scraping* pada dua klaster topik di Threads pada 21 November 2026. Batasan utamanya adalah sifat data observasional *cross-sectional*, tidak tersedianya metadata jumlah pengikut (*followers*) akun pengunggah, tidak tersedianya cap waktu tayang algoritmik, serta klasifikasi sentimen yang masih menggunakan leksikon baseline. Protokol anotasi manual dua penilai telah disiapkan pada 20% sampel, tetapi nilai Cohen's κ final belum diintegrasikan; karena itu, hasil sentimen dalam naskah ini harus dibaca sebagai baseline komputasional yang konsisten, bukan sebagai label manual yang telah tervalidasi.

Tesis utama penelitian ini menegaskan bahwa meskipun topik *doom spending* lebih sarat sentimen negatif dibandingkan *frugal living*, daya jangkau interaksi dan kedalaman diskusi di Threads justru lebih kuat digerakkan oleh wacana *frugal living* yang pragmatis, dukungan bukti visual (media), dan elaborasi narasi (*word count*), melampaui efek polaritas sentimen semata.

### 1.5 Sistematika Penulisan

Naskah ini diorganisasikan mengikuti struktur artikel ilmiah standar. Bagian 2 meninjau literatur ekonomi perilaku, perbandingan sosial, dan statistika media sosial. Bagian 3 menjelaskan desain penelitian, definisi variabel, protokol reliabilitas, lima tahap prosedur utama, serta analisis pelengkap (ANOVA, korelasi, dan regresi linear). Bagian 4 memaparkan hasil empiris lengkap dari 3.171 observasi beserta visualisasi grafik. Bagian 5 membahas interpretasi substansi, implikasi teoritis–praktis, dan keterbatasan. Bagian 6 menyajikan kesimpulan dan rekomendasi riset mendatang. Tabel dan gambar utama diletakkan dekat dengan pembahasan hasil, sedangkan uji sensitivitas, leksikon, dan tabel kontribusi ditempatkan di lampiran.

## 2. Tinjauan Pustaka (Literature Review)

### 2.1 Landasan Ekonomi Perilaku: Frugal Living vs. Doom Spending

Dalam *Prospect Theory*, Kahneman dan Tversky (1979) membuktikan bahwa keputusan ekonomi individu kerap menyimpang dari rasionalitas klasik akibat bias kognitif seperti *loss aversion* dan *present bias*. Praktik *frugal living* berupaya mengatasi *present bias* melalui kontrol anggaran ketat dan penundaan kepuasan demi stabilitas finansial jangka panjang. Sebaliknya, *doom spending* muncul ketika ketidakpastian ekonomi jangka panjang dipersepsikan terlalu tinggi, sehingga individu mengalihkan uang untuk konsumsi emosional jangka pendek (*instant gratification*)—yang kian dipermudah oleh layanan kredit digital (PayLater) karena meminimalkan rasa sakit psikologis saat membayar (*pain of paying*) (Prelec & Loewenstein, 1998).

O'Donoghue dan Rabin (1999) menunjukkan bahwa individu dengan *present bias* cenderung memilih ganjaran kecil yang segera tersedia daripada ganjaran besar yang tertunda, kecuali terdapat mekanisme komitmen yang membuat pilihan impulsif menjadi lebih mahal. Media sosial dapat berfungsi sebagai mekanisme komitmen sekaligus panggung identitas: pengguna yang mempublikasikan target tabungan atau rincian anggaran membangun akuntabilitas sosial, tetapi juga menghadapi risiko perbandingan sosial dan penilaian moral. Sebaliknya, narasi *doom spending* menormalisasi pengeluaran sebagai bentuk *self-care*, sehingga batas antara pemulihan psikologis yang sehat dan pelarian finansial menjadi kabur. Ketegangan normatif inilah yang membuat kedua topik relevan untuk dianalisis bukan hanya sebagai pilihan anggaran, tetapi sebagai wacana moral tentang bagaimana uang seharusnya digunakan.

### 2.2 Perbandingan Sosial dan Dinamika Emosi Media Sosial

Menurut *Social Comparison Theory* (Festinger, 1954), paparan konten gaya hidup orang lain di media sosial memicu perbandingan ke atas (*upward social comparison*). Dalam konteks keuangan digital, paparan foto liburan maupun tangkapan layar tabungan dapat memicu inspirasi aspiratif atau sebaliknya memicu kecemasan, defensivitas, dan konflik moral di ruang komentar. Studi Berger dan Milkman (2012) menunjukkan bahwa konten dengan gairah emosional tinggi (*high-arousal*) serta nilai kegunaan praktis (*practical utility*) memiliki probabilitas penyebaran lebih tinggi dibandingkan unggahan datar. Temuan tersebut relevan untuk Threads karena platform ini menggabungkan percakapan publik, kutipan, dan balasan berantai yang memungkinkan sebuah unggahan menjadi ruang diskusi kolektif.

Literatur tentang *negativity bias* menunjukkan bahwa informasi negatif cenderung lebih menonjol, lebih cepat diproses, dan lebih mudah diingat daripada informasi positif (Rozin & Royzman, 2001). Namun, dominasi negativitas tidak otomatis berarti konten negatif paling banyak dibagikan. Pada platform yang mendorong percakapan, konten yang memicu pertanyaan, perbandingan pengalaman, atau berbagi tips dapat memperoleh keterlibatan lebih tinggi daripada konten yang hanya mengekspresikan kemarahan. Dengan demikian, valensi emosi dan nilai guna praktis perlu diuji secara bersamaan, bukan diasumsikan saling menggantikan.

### 2.3 Karakteristik Statistika Data Media Sosial dan Kesenjangan Riset

Secara statistik, metrik interaksi media sosial hampir selalu melanggar asumsi normalitas parametrik akibat distribusi *heavy-tailed*, *right-skewed*, *zero-inflation*, dan *overdispersion* ekstrem (varians jauh lebih besar daripada rata-rata). Pada data seperti ini, rata-rata aritmetika mudah tertarik oleh segelintir unggahan viral, sedangkan median dan statistik robust lebih menggambarkan pengalaman unggahan tipikal. Uji parametrik seperti ANOVA juga rentan terhadap pelanggaran normalitas dan heteroskedastisitas, sehingga uji berbasis peringkat seperti Kruskal–Wallis dan Dunn's *post-hoc* lebih tepat untuk perbandingan kelompok.

Kesenjangan pada banyak studi deskriptif sebelumnya adalah ketergantungan pada rata-rata aritmetika dan uji parametrik yang bias terhadap *outlier*, tidak dilaporkannya ukuran efek (*effect size*) seperti Cramér's V dan ε², serta absennya kontrol variabel format konten (panjang teks dan keberadaan gambar) dalam model multivariat. Selain itu, definisi “viral” sering kali arbitrer dan tidak diuji ketahanannya terhadap ambang alternatif. Penelitian ini menjawab celah tersebut melalui integrasi ANOVA yang dibandingkan dengan Kruskal–Wallis, korelasi Pearson/Spearman, regresi linear sederhana dan berganda, Regresi Logistik Biner, Regresi Binomial Negatif, *average marginal effects*, dan uji sensitivitas ambang *high-engagement*.

### 2.4 Sintesis dan Posisi Penelitian

Dari tinjauan di atas, dapat dirumuskan kerangka konseptual sebagai berikut. Pertama, distribusi interaksi media sosial tidak normal dan sangat terkonsentrasi; karena itu H1a diuji dengan Shapiro–Wilk, Kolmogorov–Smirnov, skewness, kurtosis, proporsi *outlier* IQR, pangsa 20% teratas, dan Gini. Kedua, topik dan sentimen tidak independen: wacana *doom spending* memuat lebih banyak keluhan dan kecemasan, sedangkan *frugal living* memuat lebih banyak capaian dan tips; karena itu H1b diuji dengan Chi-Square dan adjusted residuals. Ketiga, topik yang menawarkan nilai guna praktis dan memicu pengalaman partisipatif diperkirakan menghasilkan diskusi lebih dalam; karena itu H1c diuji dengan Kruskal–Wallis dan Dunn's *test*. Keempat, rata-rata *log engagement* diperkirakan berbeda antar-kuadran; karena itu H1d diuji dengan ANOVA dan dibandingkan dengan Kruskal–Wallis. Kelima, panjang teks diperkirakan berkorelasi positif dengan *log engagement* (H1e), dan secara bersama topik, sentimen, panjang teks, serta media diperkirakan menjelaskan *log engagement* (H1f) melalui regresi linear berganda. Keenam, format konten—terutama media visual dan panjang narasi—diperkirakan lebih menentukan peluang *high-engagement* daripada valensi sentimen; karena itu H1g diuji dengan regresi logistik multivariat dan model cacah sebagai pembanding.

Posisi penelitian ini adalah menjembatani literatur ekonomi perilaku, psikologi media sosial, dan statistika terapan. Studi ini tidak mengklaim kausalitas; kontribusinya adalah menyediakan deskripsi empiris yang teliti, ukuran efek yang eksplisit, serta uji ketahanan yang transparan untuk satu konteks platform dan satu periode pengamatan.

## 3. Metodologi Penelitian (Methodology)

### 3.1 Desain Penelitian dan Sumber Data

Penelitian ini menerapkan desain kuantitatif observasional berbasis data jejak digital (*digital trace data*) dari platform Threads. Data merupakan data primer yang dikumpulkan sendiri oleh kelompok melalui *scraping* halaman publik Threads pada 21 November 2026. Populasi penelitian adalah unggahan publik berbahasa Indonesia yang membahas gaya hidup keuangan, dengan dua klaster kata kunci: (1) *doom spending*—SPayLater, SPinjam, *galbay*, PayLater, riba, dan *healing*; serta (2) *frugal living*—nabung, *budgeting*, hemat, *frugal*, dan diet hemat. Sampel diambil secara purposif (*purposive sampling*) berdasarkan relevansi kata kunci, bukan sampel acak; unit analisis adalah satu unggahan (utas induk atau balasan publik). Instrumen pengumpulan data berupa skrip *scraping* Python yang mengekspor JSON dengan field `id`, `timestamp`, `text`, `likes`, `replies`, `reposts`, `shares`, `media`, dan `url`. Skrip asli diarsipkan bersama berkas kerja kelompok, sedangkan data mentah tersedia di `data/raw/` setelah dianonimkan. Jumlah sampel bersih 3.171 unggahan, jauh melebihi syarat minimal 100 baris.

Proses pembersihan data mencakup penghapusan duplikat ID unggahan serta penyaringan unggahan kosong atau *noise* ekstrem (`word_count < 2`, seperti tanda baca tunggal “.” atau “P”). Dari 3.271 unggahan mentah (Doom Spending 2.115; Frugal Living 1.156), tidak ditemukan duplikat ID, tetapi 100 unggahan (3,06%) memiliki teks kurang dari dua kata—termasuk 30 unggahan kosong—sehingga dikeluarkan. Tidak ditemukan *missing values* pada field teks dan metrik engagement; nilai kosong pada metrik hitungan diperlakukan sebagai nol. Sampel bersih akhirnya berjumlah 3.171 unggahan (96,94% dari data mentah), terdiri atas 2.065 unggahan Doom Spending (65,12%) dan 1.106 unggahan Frugal Living (34,88%).

*Outlier* dideteksi menggunakan batas IQR: 15,61% pada likes, 4,23% pada replies, dan 11,67% pada total engagement. *Outlier* tidak dihapus karena merepresentasikan unggahan viral yang justru menjadi objek penelitian; sebagai gantinya digunakan uji non-parametrik, transformasi `log1p`, dan *standard error* robust HC3 pada model linear. Variabel kategorikal dikodekan sebagai *dummy*: `is_doom` (1 = Doom Spending, 0 = Frugal Living), `sent_Positif` dan `sent_Negatif` (referensi: Netral), serta `has_media` (1 = ada media, 0 = tidak ada). Statistik deskriptif disajikan pada Tabel 1 dan Tabel 8; visualisasi distribusi, boxplot, scatter plot, dan bar chart disajikan pada Gambar 1, Gambar 2, dan Gambar 5. Rincian pembersihan dan sebaran variabel juga dilaporkan pada `outputs/stats_results.json` dan `outputs/run_manifest.json`.

### 3.2 Klasifikasi Sentimen dan Protokol Uji Reliabilitas (Inter-Rater Reliability)

Klasifikasi polaritas sentimen membagi unggahan ke dalam tiga kelas: Positif, Negatif, dan Netral. Pada tahap pemrosesan awal yang dilaporkan dalam analisis komputasional ini, digunakan klasifikasi baseline berbasis leksikon bahasa Indonesia kontekstual Threads (mencakup kosakata slang finansial seperti *galbay*, *boncos*, *benalu*, *riba*, *cuan*, *saving*, *alhamdulillah*). Setiap unggahan diubah menjadi himpunan token huruf kecil; skor positif dan negatif dihitung dari irisan token dengan leksikon; kelas ditentukan oleh selisih skor. Leksikon lengkap disajikan pada Tabel A1 (Lampiran A).

Untuk memenuhi standar objektivitas ilmiah, rancangan metodologi menetapkan protokol verifikasi reliabilitas antar-penilai (*Inter-Rater Reliability*) pada 20% sampel acak terstratifikasi (n = 634 unggahan; terdiri atas 413 unggahan Doom Spending dan 221 unggahan Frugal Living) yang diekspor ke lembar kerja terpisah untuk dilabeli secara independen (*blinded*) oleh dua penilai menggunakan Cohen's Kappa (Cohen, 1960):

$$κ = (pₒ − pₑ) / (1 − pₑ)$$

dengan pₒ adalah proporsi kesepakatan teramati dan pₑ adalah proporsi kesepakatan yang diharapkan secara kebetulan. Nilai κ ≥ 0,61 (*Substantial*) hingga κ ≥ 0,81 (*Almost Perfect*) berdasarkan kriteria Landis dan Koch (1977) dijadikan syarat kelayakan objektivitas klasifikasi manual sebelum finalisasi arsip dataset. Templat anotasi tersedia di `data/annotations/sample_20pct_interrater_template.csv`; nilai κ final akan diisi setelah kedua penilai menyelesaikan anotasi. Karena itu, seluruh hasil inferensial dalam naskah ini menggunakan label baseline leksikon secara konsisten, dan pembaca harus memperlakukan hasil sentimen sebagai baseline komputasional, bukan sebagai kebenaran manual yang telah tervalidasi.

### 3.3 Definisi Operasional Variabel

**Total Engagement (Eᵢ).** Akumulasi seluruh interaksi publik pada unggahan ke-i, yaitu Eᵢ = likesᵢ + repliesᵢ + repostsᵢ + sharesᵢ. Variabel ini digunakan sebagai ukuran keterlibatan menyeluruh dan sebagai dasar model cacah.

**Variabel Dependen (Y): Status Interaksi Tinggi (High-Engagement / Top-Quartile Viral Tier).** Variabel biner bernilai Y = 1 apabila Eᵢ > Q3 (kuartil ke-3 seluruh data bersih, yaitu Q3 = 2,00), dan Y = 0 apabila Eᵢ ≤ 2,00. Karena tingginya frekuensi nilai kembar (*ties*) pada angka 2, kriteria ketat Eᵢ > 2 menghasilkan 587 unggahan (18,51%) pada kelas Y = 1 dan 2.584 unggahan (81,49%) pada kelas Y = 0. Definisi ini dipertahankan sebagai spesifikasi utama karena mencerminkan “ekor atas” distribusi; uji sensitivitas terhadap ambang alternatif disajikan pada Lampiran B.

**Variabel Independen.** X₁ (`is_doom`) adalah kategori topik (1 = Doom Spending, 0 = Frugal Living). X₂,Pos dan X₂,Neg adalah variabel *dummy* polaritas sentimen dengan Netral sebagai kategori referensi. X₃ (`word_count`) adalah panjang teks dalam satuan jumlah kata. X₄ (`has_media`) adalah keberadaan lampiran media gambar/video (1 = Ada, 0 = Tidak ada).

**Skala pengukuran variabel.** Topik dan polaritas sentimen berskala nominal; `has_media` dan `Y` berskala nominal biner; `likes`, `replies`, `reposts`, `shares`, `total_engagement`, dan `word_count` berskala rasio; `log_engagement` = ln(1 + total_engagement) berskala interval dan digunakan sebagai variabel dependen pada ANOVA serta regresi linear. Skala nominal pada topik/sentimen diubah menjadi *dummy* 0/1 untuk regresi; skala rasio dipertahankan untuk statistik deskriptif dan dikonversi ke logaritma hanya pada model linear.

Sebagai gambaran komposisi format, media hanya menyertai 9,84% unggahan, tetapi jauh lebih umum pada klaster Doom Spending (13,27%) daripada Frugal Living (3,44%). Rata-rata panjang teks adalah 21,11 kata (median 14; maksimum 97), dengan Doom Spending lebih panjang (22,95 kata) daripada Frugal Living (17,68 kata). Perbedaan format ini penting dikontrol karena dapat menjelaskan sebagian perbedaan keterlibatan antar-topik.

### 3.4 Alur Analisis Statistika Bertingkat

Pengolahan data dilakukan dengan Python 3.12 (`scipy`, `statsmodels`, `scikit-learn`, `pandas`, `numpy`) pada α = 0,05 melalui lima tahap utama dan satu blok analisis pelengkap. Pemilihan uji mengikuti rekomendasi literatur: Shapiro–Wilk (Shapiro & Wilk, 1965) untuk normalitas, Cramér's V (Cramér, 1946) untuk ukuran efek tabel kontingensi, Kruskal–Wallis (Kruskal & Wallis, 1952) dan Dunn's *post-hoc* (Dunn, 1964) untuk perbandingan peringkat, serta Hosmer–Lemeshow dan Nagelkerke R² (Hosmer et al., 2013; Nagelkerke, 1991) untuk kelayakan model logistik.

**Tahap 1 (Reliabilitas).** Persiapan sampel stratifikasi 20% (n = 634) dan perhitungan Cohen's κ setelah anotasi manual selesai. Tahap ini berfungsi sebagai kontrol kualitas pelabelan; hasil inferensial utama tidak menunggu κ final, tetapi status validasi dilaporkan secara transparan.

**Tahap 2 (Eksploratif Lanjutan).** Uji normalitas Shapiro–Wilk dan Kolmogorov–Smirnov, perhitungan skewness (g₁), *excess kurtosis* (g₂), deteksi *outlier* berbasis batas atas Q3 + 1,5 × IQR, proporsi Hukum Pareto 80/20, dan Koefisien Gini (G; Gini, 1912). Gini dihitung dari seluruh distribusi:

$$G = (2 Σ i · x₍ᵢ₎) / (n Σ xᵢ) − (n + 1) / n$$

dengan x₍ᵢ₎ adalah nilai terurut naik. Pangsa 20% teratas dihitung dari jumlah nilai 20% observasi terbesar dibagi total nilai.

**Tahap 3 (Uji Asosiasi).** Uji Pearson Chi-Square (χ²), *effect size* Cramér's V, serta *adjusted standardized residuals* (|z| > 1,96):

$$V = √(χ² / [N · min(r − 1, c − 1)])$$

**Tahap 4 (Komparasi Non-Parametrik).** Uji Kruskal–Wallis (H) disertai *effect size* ε² untuk membandingkan distribusi *replies* pada empat kuadran non-netral (n = 1.105), dilanjutkan Dunn's *post-hoc test* terkoreksi Bonferroni (αadj = 0,05/6 = 0,0083):

$$ε² = (H − k + 1) / (N − k)$$

**Tahap 5 (Pemodelan Multivariat).** Estimasi Regresi Logistik Biner:

$$ln[P(Y = 1) / (1 − P(Y = 1))] = β₀ + β₁X₁ + β₂X₂,Pos + β₃X₂,Neg + β₄X₃ + β₅X₄$$

Model dievaluasi menggunakan VIF, *Odds Ratio* (Exp(B)) beserta 95% CI, Omnibus LR Test, uji kelayakan Hosmer–Lemeshow, Nagelkerke Pseudo-R², ROC-AUC, dan Brier score. Untuk memudahkan interpretasi, dihitung *average marginal effects* (AME) dalam poin persentase. Ketahanan hasil diuji dengan Regresi Binomial Negatif atas data cacah `total_engagement` (dispersi tetap α = 1,0; Hilbe, 2011; Cameron & Trivedi, 2013) dan *zero-inflated negative binomial* (ZINB) dengan dispersi diestimasi sebagai pembanding yang lebih fleksibel (Lambert, 1992). Terakhir, dilakukan uji sensitivitas definisi Y: E > Q3 (utama), E ≥ Q3, E ≥ P90, serta 20% dan 25% teratas dengan pemecahan *tie* acak.

**Analisis Pelengkap (ANOVA, Korelasi, dan Regresi Linear).** Untuk menjawab H1d–H1f, dilakukan analisis parametrik dan pembandingnya. Pertama, ANOVA one-way pada `log_engagement` antar empat kuadran, dilengkapi uji Levene (Levene, 1960) untuk homogenitas varians, Shapiro–Wilk per kelompok, *effect size* η² (Cohen, 1988), dan *post-hoc* Tukey HSD (Tukey, 1949). Karena asumsi normalitas dan homogenitas kemungkinan dilanggar, ANOVA dibandingkan langsung dengan Kruskal–Wallis pada outcome yang sama; uji Welch (Welch, 1951) juga dilaporkan sebagai alternatif parametrik yang tidak mengasumsikan varians sama. Keputusan inferensial mengikuti uji yang asumsinya paling sesuai. Kedua, korelasi Pearson dan Spearman dihitung antara `word_count` dan `log_engagement`, serta beberapa pasangan metrik lain sebagai pemeriksaan pendahuluan.

Ketiga, regresi linear sederhana dan berganda diestimasi dengan OLS:

$$log(Eᵢ + 1) = α + β · word_countᵢ + εᵢ$$

$$log(Eᵢ + 1) = β₀ + β₁X₁ + β₂X₂,Pos + β₃X₂,Neg + β₄X₃ + β₅X₄ + εᵢ$$

Uji asumsi mencakup normalitas residual (Shapiro–Wilk dan Q–Q plot), homoskedastisitas (Breusch–Pagan; Breusch & Pagan, 1979), independensi residual (Durbin–Watson; Durbin & Watson, 1950), multikolinearitas (VIF), dan linearitas (scatter plot + LOWESS/residual versus fitted). Karena residual tidak normal dan heteroskedastik, *standard error* robust HC3 digunakan; koefisien pada skala log diinterpretasikan sebagai perubahan persentase geometric mean melalui 100 × (exp(β) − 1). Model sederhana dan berganda dibandingkan menggunakan R², adjusted R², uji F, AIC, BIC, dan RMSE.

### 3.5 Perangkat Lunak dan Reproduksibilitas

Seluruh analisis direproduksi melalui satu perintah (`python run_pipeline.py`) dengan *random seed* 42. Pipeline menggunakan pandas (McKinney, 2010), SciPy (Virtanen et al., 2020), statsmodels (Seabold & Perktold, 2010), dan scikit-learn (Pedregosa et al., 2011). Pipeline menulis dataset analisis, tabel CSV/Markdown, gambar 300 dpi, ringkasan JSON, dan manifest yang memuat versi paket serta checksum berkas masukan. Struktur repositori, dependensi, dan instruksi menjalankan ulang dijelaskan di `README.md` dan `docs/REPRODUCIBILITY.md`. Kode sumber berada di `src/frugal_doom/`, test di `tests/`, dan naskah di `docs/paper/paper.md`.

### 3.6 Etika Penelitian

Penelitian menggunakan unggahan yang tersedia publik di Threads dan tidak melakukan interaksi dengan pengguna. Untuk rilis publik, identitas akun—username, URL profil, URL media, dan kutipan—dihapus dari `data/raw/`; berkas mentah disimpan secara privat di `archive/source_data/`. Analisis dilakukan pada tingkat agregat dan kutipan ilustratif dibatasi pada informasi yang diperlukan. Pengguna data tetap bertanggung jawab mematuhi ketentuan layanan platform dan regulasi perlindungan data yang berlaku. Penelitian ini tidak mengklaim persetujuan etik institusional; karena itu, penggunaan data untuk publikasi formal perlu disesuaikan dengan kebijakan kampus masing-masing.

## 4. Hasil Penelitian (Results)

### 4.1 Tahap 1: Persiapan Sampel dan Status Reliabilitas Pelabelan

Sebanyak 20% sampel terstratifikasi (n = 634 unggahan: 413 Doom Spending dan 221 Frugal Living) telah diekstraksi secara acak terkendali (`random_state=42`) untuk audit *Inter-Rater Reliability*. Sampel tersebut diseimbangkan secara proporsional terhadap topik, bukan terhadap sentimen, sehingga komposisi kelas sentimen dalam sampel mengikuti distribusi baseline. Pada hasil komputasi awal ini, seluruh 3.171 unggahan diklasifikasikan terlebih dahulu menggunakan model baseline leksikon guna menguji stabilitas alur inferensial; integrasi final nilai Cohen's κ dilakukan setelah dua penilai menyelesaikan anotasi independen pada berkas templat 20% tersebut.

Status ini perlu ditekankan: nilai κ final belum tersedia, sehingga hasil sentimen di bawah ini merupakan *baseline* yang konsisten secara internal, bukan label manual yang telah tervalidasi. Konsekuensinya, kesimpulan tentang polaritas sentimen harus dibaca dengan hati-hati, terutama karena kelas Netral mencakup 65,15% observasi dan berpotensi menyerap sarkasme atau campuran emosi. Validasi manual pada 20% sampel merupakan langkah wajib sebelum naskah diajukan untuk publikasi final.

### 4.2 Tahap 2: Analisis Distribusi, Normalitas, Outlier, dan Ketimpangan Pareto

Hasil pengujian distribusi terhadap seluruh 3.171 unggahan membuktikan pelanggaran normalitas yang sangat ekstrem pada seluruh metrik interaksi (Tabel 1).

**Tabel 1. Statistika deskriptif, uji normalitas, deteksi outlier, dan ketimpangan Pareto (N = 3.171)**

| Metrik | Mean | Median | IQR | SD | Skewness (g₁) | Excess kurtosis (g₂) | Shapiro–Wilk W (p) | KS D (p) | Outlier IQR (%) | Top 20% share (%) | Gini |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Likes | 55,24 | 0,00 | 1,00 | 1.170,16 | 42,161 | 2.000,401 | 0,0214 (<0,001) | 0,4812 (<0,001) | 15,61% | 99,52% | 0,9869 |
| Replies | 7,34 | 0,00 | 1,00 | 160,59 | 30,991 | 1.011,169 | 0,0206 (<0,001) | 0,4841 (<0,001) | 4,23% | 98,50% | 0,9835 |
| Total engagement | 66,95 | 1,00 | 2,00 | 1.348,77 | 39,434 | 1.802,008 | 0,0234 (<0,001) | 0,4802 (<0,001) | 11,67% | 99,31% | 0,9855 |

*Catatan. Shapiro–Wilk dihitung pada seluruh observasi (N < 5.000). KS = Kolmogorov–Smirnov terhadap distribusi normal terstandardisasi. Outlier = observasi di atas Q3 + 1,5 × IQR. Top 20% share = pangsa metrik yang dikuasai 20% unggahan teratas. Gini dihitung dari seluruh distribusi.*

Seluruh metrik gagal memenuhi asumsi normalitas (p < 0,001 baik pada Shapiro–Wilk maupun Kolmogorov–Smirnov). Disparitas antara rata-rata (likes = 55,24) dan median (0,00), serta nilai skewness di atas 30 dan *excess kurtosis* melampaui 1.000 (*extremely leptokurtic*), menunjukkan struktur *right-skewed* dan *zero-inflated* yang tajam. Sebanyak 53,99% unggahan tidak memperoleh likes, 69,00% tidak memperoleh replies, dan 43,17% memiliki total engagement nol.

Ketimpangan interaksi jauh melampaui Hukum Pareto klasik 80/20 (Pareto, 1896): 20% unggahan teratas menguasai 99,52% dari seluruh likes, 98,50% dari seluruh replies, dan 99,31% dari total engagement (Koefisien Gini > 0,98). Gambar 1A menyajikan kurva Lorenz untuk ketiga metrik; 80% unggahan terbawah hanya menyumbang 0,48% likes, sehingga kurva menempel di sumbu horizontal sebelum melonjak tajam di ujung kanan. Gambar 1B merangkum pangsa 20% teratas dan menunjukkan bahwa ketiga metrik berada jauh di atas patokan Pareto 80%. Pola ini konsisten dengan struktur *winner-take-all*: segelintir utas pemantik menarik mayoritas atensi, sementara ribuan balasan di bawahnya hanya memperoleh interaksi mikro. Hipotesis H1a diterima sepenuhnya.

![Gambar 1. Ketimpangan distribusi interaksi di Threads. Panel A: kurva Lorenz untuk likes, replies, dan total engagement; panel B: pangsa interaksi yang dikuasai 20% unggahan teratas.](figures/figure_1_pareto_lorenz.png)

### 4.3 Tahap 3: Uji Asosiasi Kategori Topik dan Polaritas Sentimen

Tabulasi silang antara kategori gaya hidup finansial dan polaritas sentimen menunjukkan hubungan yang signifikan secara statistik (Tabel 2). Syarat validitas Uji Chi-Square terpenuhi dengan baik karena frekuensi harapan minimum sebesar 148,23 (≫5). Hasil uji menunjukkan χ²(2, N = 3.171) = 42,9256, p = 4,77 × 10⁻¹⁰, sehingga H1b diterima. Nilai *effect size* Cramér's V = 0,1163 mengindikasikan asosiasi berkekuatan kecil namun sangat signifikan secara statistik.

**Tabel 2. Tabulasi silang topik × sentimen dengan adjusted standardized residuals**

| Kategori topik | Negatif n (%) [z] | Netral n (%) [z] | Positif n (%) [z] | Total n (%) |
|---|---|---|---|---|
| Doom Spending | 325 (15,74%) [+5,276] | 1.351 (65,42%) [+0,437] | 389 (18,84%) [-4,887] | 2.065 (65,12%) |
| Frugal Living | 100 (9,04%) [-5,276] | 715 (64,65%) [-0,437] | 291 (26,31%) [+4,887] | 1.106 (34,88%) |
| Total | 425 (13,40%) | 2.066 (65,15%) | 680 (21,44%) | 3.171 (100,00%) |

*Catatan. Angka dalam kurung adalah persentase per baris; angka dalam kurung siku adalah adjusted standardized residual (|z| > 1,96 menandakan sel yang menyimpang signifikan pada α = 0,05).*

Pemeriksaan *adjusted standardized residuals* memperjelas arah polarisasi. Wacana Doom Spending memiliki proporsi sentimen Negatif yang secara signifikan lebih tinggi daripada Frugal Living (15,74% vs. 9,04%; z = +5,276) dan sentimen Positif lebih rendah (18,84% vs. 26,31%; z = -4,887). Sebaliknya, wacana Frugal Living memiliki proporsi sentimen Positif yang secara signifikan lebih tinggi daripada Doom Spending (26,31% vs. 18,84%; z = +4,887) dan sentimen Negatif lebih rendah (9,04% vs. 15,74%; z = -5,276). Proporsi sentimen Netral relatif setara pada kedua klaster (65,42% vs. 64,65%; |z| = 0,437 < 1,96). Dengan demikian, asosiasi topik–sentimen bukan sekadar artefak ukuran sampel besar, meskipun besarnya asosiasi tergolong kecil.

### 4.4 Tahap 4: Uji Komparasi Intensitas Diskusi (Replies) Antar-Kuadran

Sebanyak n = 1.105 unggahan bersentimen non-netral dipetakan ke dalam empat kuadran untuk menguji perbedaan distribusi *replies* (Tabel 3 dan Tabel 4). Uji Kruskal–Wallis menunjukkan perbedaan distribusi *replies* yang sangat signifikan di antara keempat kuadran (H(3) = 55,1633, p = 6,34 × 10⁻¹², ε² = 0,0474), sehingga H1c diterima. Ukuran efek ε² = 0,0474 tergolong kecil–menengah: perbedaan kelompok nyata, tetapi masih banyak variasi *replies* yang tidak dijelaskan oleh kuadran topik–sentimen.

**Tabel 3. Statistik peringkat replies antar empat kuadran topik–sentimen (n = 1.105)**

| Kuadran kombinasi | n | Median | IQR | Mean replies | Mean rank |
|---|---|---|---|---|---|
| Frugal–Positif | 291 | 0,0 | 1,0 | 21,478 | 631,636 |
| Frugal–Negatif | 100 | 0,0 | 1,0 | 22,060 | 610,350 |
| Doom–Positif | 389 | 0,0 | 0,0 | 0,632 | 504,731 |
| Doom–Negatif | 325 | 0,0 | 0,0 | 2,566 | 522,718 |

*Catatan. Uji Kruskal–Wallis: H(3) = 55,1633; p < 0,001; ε² = 0,0474. Mean rank dihitung dari seluruh 1.105 observasi.*

**Tabel 4. Dunn's post-hoc test dengan koreksi Bonferroni**

| Pasangan kuadran | Z | p (raw) | p (Bonferroni) | Signifikan (α = 0,05) |
|---|---|---|---|---|
| Frugal–Positif vs. Frugal–Negatif | 0,7471 | 0,4550 | 1,0000 | Tidak |
| Frugal–Positif vs. Doom–Positif | 6,6615 | 2,71 × 10⁻¹¹ | 1,63 × 10⁻¹⁰ | Ya |
| Frugal–Positif vs. Doom–Negatif | 5,4907 | 4,00 × 10⁻⁸ | 2,40 × 10⁻⁷ | Ya |
| Frugal–Negatif vs. Doom–Positif | 3,8326 | 1,27 × 10⁻⁴ | 7,61 × 10⁻⁴ | Ya |
| Frugal–Negatif vs. Doom–Negatif | 3,1177 | 0,0018 | 0,0109 | Ya |
| Doom–Positif vs. Doom–Negatif | -0,9738 | 0,3302 | 1,0000 | Tidak |

*Catatan. Enam perbandingan berpasangan; p Bonferroni = min(1, p raw × 6). α = 0,05.*

Pola uji lanjut ini menghasilkan temuan kunci yang tegas: semua perbandingan lintas topik signifikan, di mana kuadran Frugal–Positif (MeanRank = 631,64) dan Frugal–Negatif (610,35) memicu diskusi secara signifikan lebih tinggi dibandingkan Doom–Positif (504,73) maupun Doom–Negatif (522,72). Sebaliknya, tidak terdapat perbedaan signifikan antar-sentimen dalam topik yang sama (Frugal–Positif vs. Frugal–Negatif, pBonf = 1,00; Doom–Positif vs. Doom–Negatif, pBonf = 1,00). Dengan kata lain, topik lebih menentukan kedalaman diskusi daripada valensi sentimen. Pola ini tercermin pada Gambar 2: sebaran kotak log-*replies* kuadran Frugal berada di atas nol (IQR = 1,0), sementara kedua kuadran Doom terkonsentrasi di nol (IQR = 0,0) dengan beberapa *outlier* ekstrem.

Perlu dicatat bahwa median *replies* bernilai nol di semua kuadran. Perbedaan yang terdeteksi Kruskal–Wallis terutama berasal dari perbedaan *mean rank* pada ekor distribusi, bukan dari unggahan tipikal. Implikasinya, wacana Frugal Living tidak membuat setiap unggahan lebih ramai, tetapi lebih sering menghasilkan unggahan yang masuk ke ekor diskusi panjang.

![Gambar 2. Distribusi ln(1 + replies) menurut kuadran topik–sentimen. Kotak menunjukkan IQR, garis tengah menunjukkan median, dan titik menunjukkan outlier.](figures/figure_2_quadrant_replies.png)

### 4.5 Tahap 5: Pemodelan Regresi Logistik Biner dan Validasi Binomial Negatif

Pengujian asumsi multikolinearitas menghasilkan nilai VIF antara 1,0256 hingga 1,1839 (≪5), memastikan seluruh prediktor bebas dari masalah kolinearitas. Hasil estimasi Regresi Logistik Biner disajikan pada Tabel 5 dan divisualisasikan melalui *forest plot* pada Gambar 3. Model secara simultan signifikan (Omnibus LR χ²(5) = 216,1670; p = 9,84 × 10⁻⁴⁵) dan terkalibrasi baik (Hosmer–Lemeshow χ²(8) = 13,4539; p = 0,0972). Nagelkerke R² = 0,1069 (Cox & Snell R² = 0,0659) menunjukkan bahwa kelima prediktor berbasis teks dan metadata konten mampu menjelaskan 10,69% variabilitas peluang keterlibatan tinggi tanpa menyertakan variabel jumlah pengikut akun. ROC-AUC = 0,6775 menunjukkan daya diskriminasi yang cukup untuk pemodelan konten media sosial murni, sedangkan Brier score = 0,1389 menunjukkan kalibrasi probabilitas yang wajar.

**Tabel 5. Estimasi regresi logistik biner untuk high-engagement (Y = 1 jika total engagement > 2; N = 3.171)**

| Variabel prediktor | β | SE | Wald z | p | OR | 95% CI | VIF |
|---|---|---|---|---|---|---|---|
| Konstanta | -1,6527 | 0,0897 | -18,4273 | <0,001 | 0,1915 | [0,1607; 0,2283] | — |
| X₁: Doom Spending | -0,8600 | 0,1027 | -8,3716 | <0,001 | 0,4232 | [0,3460; 0,5175] | 1,0638 |
| X₂,Pos: Positif | -0,1322 | 0,1233 | -1,0721 | 0,2837 | 0,8762 | [0,6881; 1,1157] | 1,1839 |
| X₂,Neg: Negatif | +0,1038 | 0,1417 | +0,7328 | 0,4637 | 1,1094 | [0,8404; 1,4645] | 1,0824 |
| X₃: Panjang teks | +0,0230 | 0,0024 | +9,4883 | <0,001 | 1,0232 | [1,0184; 1,0281] | 1,1593 |
| X₄: Media | +1,3775 | 0,1367 | +10,0756 | <0,001 | 3,9649 | [3,0329; 5,1833] | 1,0256 |

*Catatan. β = koefisien log-odds; OR = exp(β); CI = confidence interval. X₁ = Doom Spending (1) vs. Frugal Living (0); X₂,Pos/X₂,Neg = dummy sentimen dengan Netral sebagai referensi; X₃ = jumlah kata; X₄ = keberadaan media. VIF dihitung dari matriks prediktor tanpa konstanta. Nagelkerke R² = 0,1069; AUC = 0,6775.*

Interpretasi substansi *odds ratio* mendukung sebagian H1g. Keberadaan media (X₄) merupakan prediktor terkuat: unggahan yang menyertakan gambar atau video memiliki *odds* 3,96 kali lipat lebih tinggi (95% CI: 3,03–5,18) untuk mencapai kuartil interaksi teratas dibandingkan unggahan teks polos. Kategori topik (X₁) berpengaruh negatif bagi Doom Spending: mengontrol panjang teks, media, dan sentimen, unggahan Doom Spending memiliki *odds* 57,68% lebih rendah (OR = 0,4232) dibanding Frugal Living—ekuivalen dengan *odds* unggahan Frugal Living sebesar 2,36 kali lipat lebih tinggi. Panjang teks (X₃) berpengaruh positif konsisten: setiap penambahan satu kata meningkatkan *odds* sebesar 2,32% (OR = 1,0232); secara kumulatif, unggahan yang lebih panjang 30 kata memiliki *odds* sekitar 1,99 kali lipat (e^(30 × 0,0230)) dibandingkan unggahan singkat.

Polaritas sentimen (X₂) tidak signifikan secara parsial: baik sentimen Positif (p = 0,2837) maupun Negatif (p = 0,4637) memiliki rentang 95% CI yang melintasi angka 1,0. Ini menandakan valensi sentimen tidak lagi membedakan peluang masuk kuartil atas setelah topik, panjang teks, dan keberadaan media dikontrol.

![Gambar 3. Forest plot odds ratio model logistik dengan interval kepercayaan 95%. Garis putus-putus menunjukkan OR = 1,0; titik biru menandakan p < 0,05.](figures/figure_3_forest_logit.png)

![Gambar 4. Diagnostik model logistik. Panel A: kurva ROC (AUC = 0,6775); panel B: kalibrasi Hosmer–Lemeshow (probabilitas prediksi versus proporsi observasi).](figures/figure_4_model_diagnostics.png)

Untuk memastikan temuan tidak bergantung pada ambang batas Q3, dilakukan estimasi Regresi Binomial Negatif pada variabel cacah asli `total_engagement` (Tabel 6). Model Binomial Negatif dengan dispersi tetap α = 1,0 sepenuhnya mengonfirmasi arah dan signifikansi tiga prediktor utama: keberadaan media melipatgandakan ekspektasi jumlah interaksi hingga 6,51 kali (IRR = 6,5096), panjang teks meningkatkan interaksi sebesar 1,46% per kata (IRR = 1,0146), dan topik Doom Spending menghasilkan ekspektasi interaksi 76,21% lebih rendah (IRR = 0,2379) daripada Frugal Living. Pada model ini, sentimen negatif tampak menurunkan ekspektasi total interaksi sebesar 22,17% (IRR = 0,7783; p < 0,001), tetapi perlu dicatat bahwa parameter dispersi dikunci pada α = 1,0 sehingga *standard error* cenderung lebih sempit pada data ber-*overdispersion* ekstrem. Ketika dispersi diestimasi melalui ZINB (Lampiran B), arah koefisien tetap sama, tetapi efek sentimen negatif tidak lagi signifikan (p = 0,1451). Karena itu, efek sentimen pada volume interaksi tidak dapat dianggap robust, sementara efek topik, media, dan panjang teks tetap konsisten.

**Tabel 6. Regresi binomial negatif pada data cacah total engagement (N = 3.171)**

| Variabel prediktor | β | SE | p | IRR | 95% CI IRR |
|---|---|---|---|---|---|
| Konstanta | +3,9958 | 0,0357 | <0,001 | 54,3712 | [50,6932; 58,3161] |
| X₁: Doom Spending | -1,4361 | 0,0390 | <0,001 | 0,2379 | [0,2203; 0,2568] |
| X₂,Pos: Positif | -0,0087 | 0,0478 | 0,8559 | 0,9913 | [0,9026; 1,0888] |
| X₂,Neg: Negatif | -0,2506 | 0,0555 | <0,001 | 0,7783 | [0,6981; 0,8679] |
| X₃: Panjang teks | +0,0145 | 0,0010 | <0,001 | 1,0146 | [1,0126; 1,0166] |
| X₄: Media | +1,8733 | 0,0608 | <0,001 | 6,5096 | [5,7782; 7,3336] |

*Catatan. Model GLM binomial negatif dengan parameter dispersi tetap α = 1,0; IRR = exp(β). Definisi prediktor mengikuti Tabel 5. Model ini dipertahankan sebagai robustness check terhadap ambang Q3.*

Untuk memudahkan pembacaan besaran efek pada skala probabilitas, Tabel 7 menyajikan *average marginal effects* (AME). Keberadaan media meningkatkan probabilitas *high-engagement* sebesar 19,20 poin persentase (95% CI: 15,62–22,79), topik Doom Spending menurunkannya sebesar 11,99 poin persentase (95% CI: -14,74 sampai -9,24), dan setiap tambahan satu kata meningkatkan probabilitas sebesar 0,32 poin persentase (95% CI: 0,26–0,38). Efek sentimen positif (-1,84 pp) dan negatif (+1,45 pp) tidak signifikan, konsisten dengan hasil OR pada Tabel 5.

**Tabel 7. Average marginal effects model logistik (poin persentase)**

| Variabel | Efek marginal (pp) | SE (pp) | z | p | 95% CI (pp) |
|---|---|---|---|---|---|
| X₁: Doom Spending | -11,99 | 1,40 | -8,55 | <0,001 | [-14,74; -9,24] |
| X₂,Pos: Positif | -1,84 | 1,72 | -1,07 | 0,2835 | [-5,21; 1,52] |
| X₂,Neg: Negatif | 1,45 | 1,97 | 0,73 | 0,4636 | [-2,42; 5,32] |
| X₃: Panjang teks | 0,32 | 0,03 | 9,83 | <0,001 | [0,26; 0,38] |
| X₄: Media | 19,20 | 1,83 | 10,50 | <0,001 | [15,62; 22,79] |

*Catatan. Efek marginal rata-rata (AME) dihitung pada seluruh observasi. pp = poin persentase. Definisi prediktor mengikuti Tabel 5. Interval kepercayaan 95%.*

### 4.6 Analisis Pelengkap: ANOVA, Korelasi, dan Regresi Linear

**4.6.1 ANOVA one-way versus Kruskal–Wallis.** Tabel 8 merangkum rata-rata `log_engagement` per kuadran. Kuadran Frugal–Positif (mean log = 1,158) dan Frugal–Negatif (1,233) berada di atas Doom–Positif (0,695) dan Doom–Negatif (0,774). ANOVA one-way menghasilkan F(3, 1.101) = 9,226; p = 4,98 × 10⁻⁶; η² = 0,0245, sehingga H1d diterima secara parametrik. Namun, Shapiro–Wilk per kelompok menolak normalitas (p < 0,001) dan Levene menolak homogenitas varians (p = 0,0068); Welch ANOVA tetap signifikan (F = 8,002; p < 0,001), dan Kruskal–Wallis pada outcome yang sama juga signifikan (H(3) = 39,174; p < 0,001). Karena asumsi ANOVA tidak terpenuhi, Kruskal–Wallis dan Dunn's *test* (Tabel 4) dijadikan inferensi utama; ANOVA dan Tukey HSD dilaporkan sebagai pembanding eksploratif.

**Tabel 8. Statistik deskriptif log(1 + total engagement) per kuadran**

| Kuadran | n | Mean log | SD log | Median raw | Mean raw | IQR raw | Shapiro–Wilk p |
|---|---|---|---|---|---|---|---|
| Frugal–Positif | 291 | 1,158 | 1,530 | 1,00 | 333,40 | 3,00 | <0,001 |
| Frugal–Negatif | 100 | 1,233 | 1,894 | 1,00 | 284,43 | 4,23 | <0,001 |
| Doom–Positif | 389 | 0,695 | 1,127 | 0,00 | 13,21 | 1,00 | <0,001 |
| Doom–Negatif | 325 | 0,774 | 1,284 | 0,00 | 17,39 | 2,00 | <0,001 |

*Catatan. Mean log dan SD log dihitung pada skala logaritma natural; median/mean/IQR raw dikembalikan ke skala asli dengan expm1. Shapiro–Wilk per kelompok menguji normalitas dalam kelompok.*

**Tabel 9. ANOVA one-way log(1 + total engagement) antar empat kuadran**

| Sumber variasi | SS | df | MS | F | p | η² |
|---|---|---|---|---|---|---|
| Antar kelompok | 51,81 | 3 | 17,269 | 9,226 | 4,98 × 10⁻⁶ | 0,0245 |
| Dalam kelompok | 2.060,93 | 1.101 | 1,872 | — | — | — |
| Total | 2.112,74 | 1.104 | — | — | — | — |

*Catatan. Levene (median) = 4,080; p = 0,0068. Welch ANOVA F = 8,002; p < 0,001. Kruskal–Wallis H = 39,174; p < 0,001. η² = 0,0245.*

**Tabel 10. Post-hoc Tukey HSD untuk ANOVA log engagement**

| Pasangan kuadran | Selisih mean log | 95% CI | p adj | Signifikan |
|---|---|---|---|---|
| Doom–Negatif vs. Doom–Positif | -0,0794 | [-0,3439; 0,1852] | 0,8670 | Tidak |
| Doom–Negatif vs. Frugal–Negatif | 0,4592 | [0,0567; 0,8618] | 0,0179 | Ya |
| Doom–Negatif vs. Frugal–Positif | 0,3834 | [0,0993; 0,6675] | 0,0030 | Ya |
| Doom–Positif vs. Frugal–Negatif | 0,5386 | [0,1439; 0,9333] | 0,0026 | Ya |
| Doom–Positif vs. Frugal–Positif | 0,4628 | [0,1899; 0,7356] | 1,00 × 10⁻⁴ | Ya |
| Frugal–Negatif vs. Frugal–Positif | -0,0758 | [-0,4839; 0,3322] | 0,9639 | Tidak |

*Catatan. Selisih mean log positif berarti kuadran pertama memiliki rata-rata log engagement lebih tinggi. p adj = p-value terkoreksi Tukey HSD. Jika asumsi ANOVA dilanggar, hasil Tukey dibaca sebagai eksploratif dan Kruskal–Wallis/Dunn menjadi inferensi utama.*

Pola Tukey HSD konsisten dengan Dunn's *test*: semua perbandingan lintas topik signifikan, sedangkan perbandingan antar-sentimen dalam topik yang sama tidak signifikan (Doom–Positif vs. Doom–Negatif, p adj = 0,8670; Frugal–Positif vs. Frugal–Negatif, p adj = 0,9639). Dengan demikian, topik lebih menentukan rata-rata *log engagement* daripada valensi sentimen. Gambar 5 merangkum histogram, scatter plot, boxplot, dan rata-rata per kuadran.

![Gambar 5. Visualisasi pendukung analisis linear. Panel A: histogram log(1 + total engagement); panel B: scatter panjang teks versus log engagement dengan garis OLS dan LOWESS; panel C: boxplot log engagement per kuadran; panel D: rata-rata log engagement dengan 95% CI.](figures/figure_5_linear_descriptives.png)

**4.6.2 Korelasi Pearson dan Spearman.** Tabel 11 menunjukkan korelasi panjang teks dengan `log_engagement` sebesar r = 0,1603 (p = 1,06 × 10⁻¹⁹) dan ρ = 0,1843 (p = 1,25 × 10⁻²⁵), sehingga H1e diterima. Sebaliknya, korelasi Pearson antara panjang teks dan `total_engagement` mentah hanya r = 0,0188 (p = 0,2895), meskipun Spearman tetap signifikan (ρ = 0,1843); pola ini menunjukkan bahwa *outlier* ekstrem pada skala mentah menutupi hubungan monoton yang terlihat setelah transformasi log. Korelasi antar-komponen engagement juga tinggi (likes–replies r = 0,6837; total engagement–replies r = 0,7462), sehingga komponen tersebut tidak dimasukkan bersama sebagai prediktor dalam satu model regresi untuk menghindari multikolinearitas.

**Tabel 11. Korelasi Pearson dan Spearman antar variabel utama**

| Hubungan | n | Pearson r | p (Pearson) | Spearman ρ | p (Spearman) |
|---|---|---|---|---|---|
| Panjang teks ↔ log(1 + total engagement) | 3.171 | 0,1603 | 1,06 × 10⁻¹⁹ | 0,1843 | 1,25 × 10⁻²⁵ |
| Panjang teks ↔ Total engagement | 3.171 | 0,0188 | 0,2895 | 0,1843 | 1,25 × 10⁻²⁵ |
| Panjang teks ↔ Replies | 3.171 | 0,0154 | 0,3873 | 0,0436 | 0,0140 |
| Likes ↔ Replies | 3.171 | 0,6837 | <0,001 | 0,4067 | 1,24 × 10⁻¹²⁶ |
| Total engagement ↔ Replies | 3.171 | 0,7462 | <0,001 | 0,6931 | <0,001 |

*Catatan. Pearson mengukur hubungan linear; Spearman mengukur hubungan monoton berbasis peringkat. p < 0,05 menandakan korelasi signifikan secara statistik. Spearman untuk panjang teks vs log engagement dan vs total engagement identik karena transformasi log bersifat monoton.*

**4.6.3 Regresi linear sederhana dan berganda.** Model 1 (`log_engagement ~ word_count`) menghasilkan B = 0,0108 (SE = 0,0012; t = 9,143; p < 0,001), R² = 0,0257, adjusted R² = 0,0254, dan F(1, 3.169) = 83,597 (p = 1,06 × 10⁻¹⁹). Model 2 menambahkan topik, sentimen, dan media: R² = 0,0898; adjusted R² = 0,0883; F(5, 3.165) = 29,597 (p = 1,79 × 10⁻²⁹). Nilai ΔR² = 0,0641 menunjukkan bahwa topik, sentimen, dan media menambah daya jelas sebesar 6,41 poin persentase dibanding model panjang teks saja. VIF seluruh prediktor berada pada 1,0256–1,1839, jauh di bawah 5, sehingga multikolinearitas tidak menjadi masalah.

**Tabel 12. Regresi linear sederhana dan berganda pada log(1 + total engagement)**

| Variabel | Model 1 B (SE) | Model 1 p | Model 2 B (SE) | Model 2 p | Model 2 95% CI | VIF | Efek geometrik (%) |
|---|---|---|---|---|---|---|---|
| Konstanta | 0,6224 (0,0337) | <0,001 | 0,8113 (0,0455) | <0,001 | [0,7221; 0,9005] | — | — |
| Topik: Doom Spending | — | — | -0,4461 (0,0549) | <0,001 | [-0,5537; -0,3386] | 1,0638 | -35,99 |
| Sentimen positif | — | — | -0,1639 (0,0596) | 0,0060 | [-0,2808; -0,0471] | 1,1839 | -15,12 |
| Sentimen negatif | — | — | -0,0256 (0,0723) | 0,7233 | [-0,1672; 0,1160] | 1,0824 | -2,53 |
| Panjang teks (per kata) | 0,0108 (0,0012) | <0,001 | 0,0131 (0,0014) | <0,001 | [0,0102; 0,0159] | 1,1593 | 1,31 |
| Keberadaan media | — | — | 0,9435 (0,1171) | <0,001 | [0,7141; 1,1730] | 1,0256 | 156,91 |

*Catatan. Model 1 = regresi sederhana panjang teks; Model 2 = regresi berganda dengan topik, sentimen, panjang teks, dan media. SE Model 2 robust HC3. Efek geometrik = 100 × (exp(β) − 1), yaitu perubahan persentase pada geometric mean engagement.*

**Tabel 13. Perbandingan model regresi linear sederhana dan berganda**

| Model | Prediktor | R² | Adjusted R² | F | p (F) | AIC | BIC | RMSE | ΔR² |
|---|---|---|---|---|---|---|---|---|---|
| Model 1: word_count | 1 | 0,0257 | 0,0254 | 83,597 | 1,06 × 10⁻¹⁹ | 10.527,109 | 10.539,233 | 1,2717 | — |
| Model 2: multivariat | 5 | 0,0898 | 0,0883 | 29,597 | 1,79 × 10⁻²⁹ | 10.319,424 | 10.355,795 | 1,2292 | 0,0641 |

*Catatan. ΔR² = kenaikan R² dari Model 1 ke Model 2. AIC/BIC lebih rendah menunjukkan model yang lebih efisien; RMSE lebih rendah menunjukkan kesalahan prediksi lebih kecil.*

Interpretasi koefisien Model 2: setelah variabel lain dikontrol, unggahan Doom Spending memiliki geometric mean engagement 35,99% lebih rendah daripada Frugal Living (β = -0,4461; p < 0,001); setiap tambahan satu kata meningkatkan geometric mean sebesar 1,31% (β = 0,0131; p < 0,001); dan keberadaan media meningkatkan geometric mean sebesar 156,91% (β = 0,9435; p < 0,001). Sentimen positif menurunkan geometric mean sebesar 15,12% (β = -0,1639; p = 0,0060), sedangkan sentimen negatif tidak signifikan (β = -0,0256; p = 0,7233). H1f diterima secara simultan, tetapi arah efek sentimen positif berbeda dari model logistik dan perlu dibaca sebagai asosiasi bersyarat, bukan efek kausal.

Uji asumsi residual Model 2 menunjukkan Shapiro–Wilk p < 0,001, Breusch–Pagan p < 0,001, dan Durbin–Watson = 1,264, sehingga residual tidak normal, heteroskedastik, dan menunjukkan autokorelasi positif. Oleh karena itu, *standard error* HC3 digunakan dan interpretasi difokuskan pada arah serta besaran efek, bukan pada presisi prediksi individual. Gambar 6 menampilkan residual versus fitted, Q–Q plot, scale–location, dan distribusi residual. Model 2 lebih baik daripada Model 1 berdasarkan AIC, BIC, RMSE, dan adjusted R², tetapi R² = 8,98% menunjukkan bahwa sebagian besar variasi engagement dijelaskan faktor lain di luar model.

![Gambar 6. Diagnostik residual regresi linear berganda. Panel A: residual versus fitted; panel B: Q–Q plot; panel C: scale–location; panel D: distribusi residual dengan kurva normal.](figures/figure_6_linear_diagnostics.png)

### 4.7 Uji Sensitivitas Definisi High-Engagement

Karena distribusi `total_engagement` sangat bertumpuk pada nilai rendah, ambang “kuartil atas” tidak menghasilkan kelas positif tepat 25%. Definisi utama E > Q3 menghasilkan 18,51% kelas positif; definisi E ≥ Q3 menghasilkan 29,58%; E ≥ P90 menghasilkan 10,38%; dan pemilihan 20% atau 25% teratas dengan pemecahan *tie* acak menghasilkan proporsi sesuai definisi (Tabel B1, Lampiran B). Di seluruh definisi, arah efek topik Doom Spending tetap negatif dan signifikan: OR = 0,423 (utama), 0,724 (E ≥ Q3), 0,296 (E ≥ P90), 0,477 (20% teratas), dan 0,611 (25% teratas). Efek media dan panjang teks juga konsisten positif. Besaran OR topik memang berubah menurut ambang—semakin ketat ambang, semakin besar perbedaan antara Frugal Living dan Doom Spending—tetapi arah dan signifikansinya tidak berubah. Sebaliknya, efek sentimen tidak stabil: pada model logit utama tidak signifikan, pada Binomial Negatif dengan dispersi tetap negatif signifikan, dan pada ZINB dengan dispersi diestimasi kembali tidak signifikan. Kesimpulan yang paling defensible adalah bahwa topik dan format konten robust, sedangkan valensi sentimen tidak.

## 5. Pembahasan (Discussion)

### 5.1 Interpretasi Temuan Utama: Mengapa Frugal Living dan Visual Menang?

Hasil analisis empiris terhadap 3.171 unggahan mengungkapkan temuan yang sebagian menantang asumsi populer mengenai bias negativitas di media sosial.

**Konsentrasi Atensi Hiper-Pareto (99/20) dan Struktur Percakapan Threads.** Temuan bahwa 20% unggahan teratas menguasai 99,52% likes (Gini = 0,9869) mengonfirmasi sifat *winner-take-all* ekstrem dalam ekonomi atensi Threads. Hal ini terjadi karena arsitektur utas berantai memusatkan interaksi pada segelintir utas pemantik (*root threads*)—seperti pencapaian tabungan Rp100 juta bergaji Rp2 juta (58.400 likes) atau satire *frugal* IHSG vs. *travelling* (11.700 likes)—sementara ribuan balasan di bawahnya berfungsi sebagai respons mikro dengan median *replies* nol (median total engagement hanya 1,0). Dalam istilah ekonomi atensi (Simon, 1971), kelangkaan bukan terjadi pada konten, melainkan pada perhatian audiens; algoritma dan struktur percakapan kemudian memperkuat konsentrasi tersebut. Implikasinya, rata-rata aritmetika hampir tidak bermakna untuk menggambarkan “unggahan tipikal”; median, pangsa teratas, dan Gini harus dilaporkan bersama-sama.

**Kontras Polaritas Sentimen vs. Daya Picu Diskusi (Topic Dominance).** Sesuai dugaan awal (Tahap 3), wacana Doom Spending memang jauh lebih sarat sentimen negatif (z = +5,276) karena memuat kecemasan gagal bayar (*galbay*), teror penagih utang, perdebatan keharaman riba, hingga hujan kritik “iri dengki” pada utas curhat *healing*. Namun secara mengejutkan (Tahap 4 dan 5), topik Frugal Living justru mengungguli Doom Spending baik dalam intensitas diskusi (*replies*) maupun peluang mencapai kuartil interaksi teratas (OR = 2,36 dibanding Doom). Penjelasannya terletak pada nilai kegunaan praktis (*practical utility*) dan keterlibatan identitas partisipatif: unggahan *frugal living* seperti rincian pos anggaran bulanan (*budgeting*), strategi makan hemat, atau batas etis “hemat vs. pelit” mengundang warganet untuk ikut membagikan rincian gaji, membandingkan biaya hidup antar-kota, serta bertukar tips finansial secara dua arah. Sebaliknya, pada *doom spending*, banyak balasan bersifat satu arah (umpatan singkat atau penghakiman moral) yang jarang dibalas balik oleh pengguna lain. Dengan demikian, topik yang menyediakan “ruang partisipasi” lebih efektif membangun percakapan daripada topik yang hanya menyediakan “ruang keluhan”.

**Dominasi Format Konten: Bukti Visual (OR = 3,96) dan Kedalaman Narasi.** Keberadaan media visual menjadi determinan paling dominan pada semua model regresi (OR = 3,96 di Logit; IRR = 6,51 di Binomial Negatif; IRR = 6,52 di ZINB; β = 0,944 atau +156,91% geometric mean di regresi linear berganda). Dalam topik keuangan personal yang rentan dituduh “halu” atau rekayasa, lampiran gambar (tangkapan layar saldo rekening, tabel Excel pengeluaran, foto porsi makanan hemat, atau bukti tagihan PayLater) berfungsi sebagai bukti verifikasi sosial (*social proof*) yang langsung meningkatkan kredibilitas sekaligus daya henti gulir (*scroll-stopping power*). Demikian pula, panjang teks berkorelasi positif karena unggahan yang menyertakan konteks kronologis (besaran gaji, status tanggungan, kota domisili, dan alasan finansial) memberi banyak celah argumen bagi audiens untuk merespons. Temuan ini konsisten dengan gagasan bahwa konten yang menggabungkan *high-arousal* dan *practical utility* lebih mudah menyebar (Berger & Milkman, 2012), tetapi menambahkan nuansa bahwa pada Threads efek visual dan elaborasi narasi lebih kuat daripada valensi emosi.

**Menghilangnya Efek Parsial Sentimen.** Ketidaksignifikanan variabel sentimen pada Regresi Logistik (p > 0,28) menunjukkan bahwa di Threads, polaritas emosi semata tidak cukup membuat unggahan mencuat. Emosi hanya berdampak ketika dibungkus dalam topik yang resonan secara praktis (*frugal*/*budgeting*), didukung bukti visual, dan disampaikan dengan narasi yang cukup terperinci. Temuan ini tidak berarti emosi tidak penting; emosi tetap menjadi bahan bakar percakapan, tetapi bukan prediktor tunggal yang stabil setelah topik dan format dikontrol. Pada model cacah dengan dispersi tetap, sentimen negatif sempat tampak menurunkan interaksi, tetapi efek itu hilang ketika dispersi diestimasi. Ketidakstabilan ini menegaskan pentingnya uji ketahanan sebelum mengklaim efek sentimen.

**Konsistensi Parametrik dan Non-Parametrik.** ANOVA one-way pada `log_engagement` menghasilkan F(3, 1.101) = 9,226 (p < 0,001; η² = 0,0245), dan Kruskal–Wallis pada outcome yang sama menghasilkan H(3) = 39,174 (p < 0,001). Kedua uji menempatkan kuadran Frugal Living di atas kuadran Doom Spending, dengan perbedaan antar-sentimen dalam topik yang sama tidak signifikan. Regresi linear berganda juga menunjukkan arah yang konsisten: topik Doom Spending menurunkan geometric mean engagement 35,99%, media meningkatkannya 156,91%, dan setiap kata menambah 1,31%, sedangkan sentimen negatif tidak signifikan. Konvergensi tiga pendekatan—ANOVA/Tukey, Kruskal–Wallis/Dunn, dan regresi linear—memperkuat kesimpulan bahwa topik dan format konten lebih menentukan engagement daripada valensi emosi. Namun, R² = 8,98% dan pelanggaran asumsi residual mengingatkan bahwa model ini hanya menjelaskan sebagian kecil variasi; faktor akun, algoritma, dan waktu tayang tetap menjadi penjelas yang belum terukur.

### 5.2 Perbandingan dengan Literatur Terdahulu

Temuan mengenai kuatnya pengaruh *practical utility* pada unggahan *frugal living* menguatkan proposisi Berger dan Milkman (2012) bahwa konten bernilai guna praktis (*useful information*) memiliki daya sebar dan daya diskusi yang sangat tinggi, bahkan mampu melampaui konten keluhan emosional murni. Di sisi lain, ketimpangan Pareto 99/20 dan polarisasi respons pada utas saldo tabungan maupun liburan selaras dengan mekanisme *upward social comparison* (Festinger, 1954) serta fenomena *loss aversion* dalam ekonomi perilaku (Kahneman & Tversky, 1979). Paparan capaian tabungan orang lain dapat memicu aspirasi, tetapi juga rasa cemas dan defensif—reaksi yang tampak pada komentar-komentar yang menuduh *frugal* ekstrem sebagai pelit atau tidak realistis.

Regresi linear berganda pada `log_engagement` memberikan pola yang sejalan: media dan panjang teks positif, topik Doom Spending negatif, dan sentimen negatif tidak signifikan. Konvergensi antara ANOVA/Kruskal–Wallis, regresi linear, dan regresi logistik mengurangi kemungkinan bahwa temuan hanya merupakan artefak dari satu spesifikasi model. Namun, R² yang modest dan residual yang tidak normal mengingatkan bahwa hubungan ini bersifat asosiatif dan tidak lengkap.

Literatur *negativity bias* (Rozin & Royzman, 2001) akan memprediksi bahwa konten negatif lebih menonjol. Studi ini menemukan bahwa prediksi tersebut hanya berlaku pada tingkat asosiasi topik–sentimen: Doom Spending memang lebih negatif. Namun, ketika daya jangkau dan kedalaman diskusi diuji, topik Frugal Living justru unggul. Temuan ini tidak membantah *negativity bias*, tetapi menunjukkan bahwa *negativity* bukan satu-satunya mekanisme yang menentukan penyebaran. Pada platform yang mendorong percakapan, konten yang dapat digunakan dan diperdebatkan secara praktis dapat mengalahkan konten yang hanya membangkitkan emosi negatif. Dengan kata lain, valensi emosi adalah kondisi yang cukup untuk menarik perhatian awal, tetapi bukan kondisi yang cukup untuk mempertahankan percakapan.

Perbandingan dengan studi viralitas media sosial juga menunjukkan pentingnya konteks platform. Threads memiliki arsitektur balasan berantai yang berbeda dari *feed* visual Instagram atau video pendek TikTok. Pada platform berbasis teks, panjang narasi dan konteks personal dapat menjadi sinyal kredibilitas, sedangkan pada platform visual, estetika dan kecepatan konsumsi mungkin lebih dominan. Karena itu, temuan OR panjang teks dan media di sini perlu dibaca sebagai karakteristik Threads, bukan sebagai hukum universal media sosial.

### 5.3 Implikasi Teoritis dan Praktis

**Implikasi Teoritis.** Studi ini membuktikan pentingnya pengujian bertingkat multivariat pada analisis media sosial. Jika peneliti hanya berhenti pada Uji Chi-Square (Tahap 3), kesimpulan dapat terjebak pada narasi bahwa *doom spending* mendominasi emosi negatif; namun setelah dilakukan ANOVA versus Kruskal–Wallis, korelasi, regresi linear berganda, dan regresi logistik, tampak jelas bahwa struktur topik dan format visual jauh lebih menentukan interaksi dibanding polaritas sentimen. Studi ini juga menunjukkan nilai *effect size* dan *average marginal effects* dalam mencegah “signifikansi statistik tanpa makna praktis”: Cramér's V = 0,1163, η² = 0,0245, ε² = 0,0474, dan R² = 0,0898 signifikan, tetapi tergolong kecil, sehingga klaim tentang kekuatan hubungan harus proporsional.

**Implikasi Praktis.** Edukator literasi keuangan, regulator (OJK), maupun kreator konten finansial dapat memaksimalkan jangkauan edukasi di Threads dengan (1) membingkai pesan pada *budgeting* realistis dan strategi ketahanan keuangan (*frugal living* yang sehat), (2) selalu menyertakan elemen visual konkret (infografis rincian anggaran/simulasi tabel), serta (3) menuliskan narasi kontekstual yang mengakui realitas *sandwich generation* dan biaya hidup lokal. Sebaliknya, strategi yang hanya mengeksploitasi kecemasan (*doom-baiting*) mungkin menghasilkan likes, tetapi tidak serta-merta membangun diskusi yang produktif. Bagi platform, temuan tentang konsentrasi atensi dapat menjadi dasar untuk mempertimbangkan mekanisme distribusi yang lebih merata, tanpa mengorbankan kualitas percakapan.

### 5.4 Keterbatasan Penelitian dan Arah Riset Mendatang

Lima keterbatasan utama perlu dicatat secara transparan. **Pertama**, klasifikasi sentimen pada pengolahan komputasional awal ini masih berbasis leksikon yang menghasilkan proporsi kelas Netral tinggi (65,15%) sehingga berpotensi meredam sinyal sarkasme; validasi manual dua penilai (Cohen's Kappa) pada 20% sampel wajib diselesaikan untuk publikasi final. **Kedua**, penggabungan utas induk dan balasan menyebabkan *zero-inflation* tajam (Q3 = 2,00) dan membuat definisi *high-engagement* sensitif terhadap *tie*; uji sensitivitas telah dilakukan, tetapi definisi “viral” tetap merupakan konstruk analitis, bukan kategori objektif. **Ketiga**, daya jelas model masih terbatas: Nagelkerke R² = 10,69% pada model logistik dan R² = 8,98% pada regresi linear berganda, sehingga sebagian besar variasi interaksi dipengaruhi faktor eksternal seperti jumlah pengikut (*followers*) akun, algoritma rekomendasi waktu nyata, dan jam unggah; data tersebut tidak tersedia dalam korpus ini. **Keempat**, desain observasional *cross-sectional* tidak memungkinkan klaim kausal: hubungan antara media dan engagement, misalnya, dapat dipengaruhi oleh seleksi konten atau kualitas akun. **Kelima**, residual regresi linear tidak normal, heteroskedastik (Breusch–Pagan p < 0,001), dan menunjukkan autokorelasi positif (Durbin–Watson = 1,264); *standard error* HC3 telah digunakan, tetapi prediksi individual dan klaim presisi tetap terbatas.

Arah riset mendatang mencakup: (1) anotasi manual penuh dan perhitungan κ untuk memvalidasi label sentimen; (2) pengumpulan metadata pengikut, waktu tayang, dan eksposur algoritmik untuk model multilevel; (3) analisis longitudinal untuk melihat apakah wacana *doom spending* berubah setelah kenaikan suku bunga atau kebijakan PayLater; (4) penggunaan *text embeddings* atau model bahasa besar untuk menangkap sarkasme dan konteks; serta (5) estimasi ZINB dengan kovariat pada komponen inflasi nol dan model *hurdle* untuk memisahkan keputusan berpartisipasi dari intensitas partisipasi.

## 6. Kesimpulan (Conclusion)

Berdasarkan analisis statistika bertingkat terhadap 3.171 unggahan Threads, penelitian ini menyimpulkan lima temuan pokok.

**Pertama, ketimpangan atensi ekstrem.** Distribusi interaksi di Threads melanggar normalitas secara tajam (W ≤ 0,0234, p < 0,001) dan mengikuti konsentrasi hiper-Pareto di mana 20% unggahan teratas menguasai 99,52% likes dan 99,31% total engagement (Gini > 0,98). Rata-rata aritmetika tidak memadai untuk menggambarkan data seperti ini; median, pangsa teratas, dan Gini harus dilaporkan bersama.

**Kedua, asosiasi topik dan sentimen.** Terdapat asosiasi signifikan berkekuatan kecil antara gaya hidup finansial dan sentimen (χ²(2) = 42,93, p < 0,001, Cramér's V = 0,1163), di mana Doom Spending condong bersentimen negatif (z = +5,28) sementara Frugal Living condong bersentimen positif (z = +4,89). Namun, karena κ manual belum tersedia, temuan ini perlu divalidasi ulang dengan label anotasi manusia.

**Ketiga, dominasi diskusi pada klaster Frugal Living.** Uji Kruskal–Wallis (H(3) = 55,16, p < 0,001, ε² = 0,0474) dan Dunn's *post-hoc test* membuktikan bahwa kuadran Frugal–Positif dan Frugal–Negatif memicu *replies* secara signifikan lebih tinggi dibandingkan kedua kuadran Doom Spending (pBonf ≤ 0,0109). Perbedaan sentimen dalam topik yang sama tidak signifikan (pBonf = 1,00), sehingga topik lebih menentukan kedalaman diskusi daripada valensi emosi.

**Keempat, konsistensi ANOVA dan regresi linear.** ANOVA one-way pada `log_engagement` (F(3, 1.101) = 9,226; p < 0,001; η² = 0,0245) dan Kruskal–Wallis pada outcome yang sama (H(3) = 39,174; p < 0,001) menghasilkan pola yang sama: kuadran Frugal Living lebih tinggi daripada kuadran Doom Spending, sedangkan perbedaan antar-sentimen dalam topik yang sama tidak signifikan. Regresi linear berganda (R² = 0,0898; adjusted R² = 0,0883; F(5, 3.165) = 29,597; p < 0,001) menunjukkan topik Doom Spending menurunkan geometric mean engagement 35,99%, media meningkatkannya 156,91%, dan setiap kata menambah 1,31%, sementara sentimen negatif tidak signifikan. Karena residual tidak normal dan heteroskedastik, kesimpulan ini bertumpu pada SE robust HC3 dan dibaca sebagai asosiasi, bukan prediksi individual.

**Kelima, determinan utama high-engagement.** Model Regresi Logistik Biner yang terkalibrasi baik (Hosmer–Lemeshow p = 0,0972; Nagelkerke R² = 0,1069; AUC = 0,6775) menunjukkan bahwa keberadaan media visual (OR = 3,96), panjang narasi (OR = 1,023 per kata), dan topik Frugal Living (OR = 2,36 dibanding Doom Spending) merupakan pendorong utama keterlibatan tinggi, sementara polaritas sentimen tidak berpengaruh signifikan secara parsial. Uji sensitivitas menunjukkan arah efek topik, media, dan panjang teks konsisten di berbagai ambang, sedangkan efek sentimen tidak robust.

Secara keseluruhan, temuan ini menegaskan bahwa format konten (visual dan kedalaman narasi) serta konstruksi topik pragmatis lebih menentukan daya jangkau wacana finansial di Threads dibandingkan valensi emosi semata. Implikasi praktisnya, kampanye literasi keuangan sebaiknya memprioritaskan konten *budgeting* yang konkret, visual yang memverifikasi klaim, dan narasi kontekstual yang mengakui realitas ekonomi pengguna. Keterbatasan utama—label sentimen baseline, ketiadaan metadata pengikut/algoritma, dan desain *cross-sectional*—menjadi agenda riset berikutnya sebelum temuan ini digeneralisasi ke platform atau periode lain.

## Daftar Pustaka (References)

Berger, J., & Milkman, K. L. (2012). What makes online content viral? *Journal of Marketing Research, 49*(2), 192–205.

Breusch, T. S., & Pagan, A. R. (1979). A simple test for heteroscedasticity and random coefficient variation. *Econometrica, 47*(5), 1287–1294.

Cameron, A. C., & Trivedi, P. K. (2013). *Regression analysis of count data* (2nd ed.). Cambridge University Press.

Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement, 20*(1), 37–46.

Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum Associates.

Cramér, H. (1946). *Mathematical methods of statistics*. Princeton University Press.

Dunn, O. J. (1964). Multiple comparisons using rank sums. *Technometrics, 6*(3), 241–252.

Durbin, J., & Watson, G. S. (1950). Testing for serial correlation in least squares regression: I. *Biometrika, 37*(3/4), 409–428.

Festinger, L. (1954). A theory of social comparison processes. *Human Relations, 7*(2), 117–140.

Gini, C. (1912). *Variabilità e mutabilità*. Tipografia di Paolo Cuppini.

Hilbe, J. M. (2011). *Negative binomial regression* (2nd ed.). Cambridge University Press.

Hosmer, D. W., Lemeshow, S., & Sturdivant, R. X. (2013). *Applied logistic regression* (3rd ed.). John Wiley & Sons.

Kahneman, D., & Tversky, A. (1979). Prospect theory: An analysis of decision under risk. *Econometrica, 47*(2), 263–291.

Kruskal, W. H., & Wallis, W. A. (1952). Use of ranks in one-criterion variance analysis. *Journal of the American Statistical Association, 47*(260), 583–621.

Lambert, D. (1992). Zero-inflated Poisson regression, with an application to defects in manufacturing. *Technometrics, 34*(1), 1–14.

Landis, J. R., & Koch, G. G. (1977). The measurement of observer agreement for categorical data. *Biometrics, 33*(1), 159–174.

Levene, H. (1960). Robust tests for equality of variances. In I. Olkin (Ed.), *Contributions to probability and statistics: Essays in honor of Harold Hotelling* (pp. 278–292). Stanford University Press.

Lusardi, A., & Mitchell, O. S. (2014). The economic importance of financial literacy: Theory and evidence. *Journal of Economic Literature, 52*(1), 5–44.

McKinney, W. (2010). Data structures for statistical computing in Python. *Proceedings of the 9th Python in Science Conference*, 56–61.

Nagelkerke, N. J. D. (1991). A note on a general definition of the coefficient of determination. *Biometrika, 78*(3), 691–692.

O'Donoghue, T., & Rabin, M. (1999). Doing it now or later. *American Economic Review, 89*(1), 103–124.

Pareto, V. (1896). *Cours d'économie politique*. F. Rouge.

Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., & Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830.

Prelec, D., & Loewenstein, G. (1998). The red and the black: Mental accounting of savings and debt. *Marketing Science, 17*(1), 4–28.

Rozin, P., & Royzman, E. B. (2001). Negativity bias, negativity dominance, and contagion. *Personality and Social Psychology Review, 5*(4), 296–320.

Seabold, S., & Perktold, J. (2010). Statsmodels: Econometric and statistical modeling with Python. *Proceedings of the 9th Python in Science Conference*, 92–96.

Shapiro, S. S., & Wilk, M. B. (1965). An analysis of variance test for normality (complete samples). *Biometrika, 52*(3/4), 591–611.

Simon, H. A. (1971). Designing organizations for an information-rich world. In M. Greenberger (Ed.), *Computers, communications, and the public interest* (pp. 37–72). Johns Hopkins Press.

Tukey, J. W. (1949). Comparing individual means in the analysis of variance. *Biometrics, 5*(2), 99–114.

Virtanen, P., Gommers, R., Oliphant, T. E., Haberland, M., Reddy, T., Cournapeau, D., Burovski, E., Peterson, P., Weckesser, W., Bright, J., van der Walt, S. J., Brett, M., Wilson, J., Millman, K. J., Mayorov, N., Nelson, A. R. J., Jones, E., Kern, R., Larson, E., … Vázquez-Baeza, Y. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. *Nature Methods, 17*, 261–272.

Welch, B. L. (1951). On the comparison of several mean values: An alternative approach. *Biometrika, 38*(3/4), 330–336.

## Lampiran A. Leksikon Sentimen Baseline

Tabel A1 memuat leksikon yang digunakan untuk klasifikasi baseline. Leksikon ini bersifat *silver-standard*: transparan dan dapat direproduksi, tetapi belum menggantikan anotasi manual dua penilai. Pencocokan dilakukan pada level unigram; frasa multi-kata dicantumkan untuk transparansi, tetapi tidak dihitung sebagai frasa dalam skor baseline.

**Tabel A1. Leksikon sentimen baseline bahasa Indonesia**

| Kategori | Kata/frasa |
|---|---|
| Positif | alhamdulillah, aman, amin, aamiin, bagus, bahagia, balance, bangga, berkah, bersyukur, bijak, congrats, cukup, doa, doain, enak, happy, hebat, hemat, keren, lunas, mantap, mantep, membantu, motivasi, nabung, ngebantu, oke, positif, rejeki, rezeki, salut, saving, sehat, seimbang, selamat, semangat, senang, seneng, setuju, sukses, syukur, tenang, terbantu, terharu, worth |
| Negatif | anjing, anjlok, anzyng, bangkrut, beban, benalu, bodoh, boncos, boros, cape, capek, culas, dengki, denda, dosa, egois, gagal, galbay, gengsi, gila, goblok, haram, hujat, hutang, iri, jebakan, julid, kalap, kikir, konsumtif, licik, lingkaran setan, mepet, mencekik, menyesal, miskin, minus, ngeri, nyesel, nyusahin, nyungsep, panik, parasit, pelit, pusing, riba, rugi, sampah, sedih, sirik, stres, stress, susah, takut, telbay, teror, toxic, utang |

*Catatan. Leksikon bersifat silver-standard dan tidak menggantikan anotasi manual dua penilai. Pencocokan dilakukan pada level unigram; frasa multi-kata dicantumkan untuk transparansi.*

## Lampiran B. Uji Sensitivitas dan Model Pembanding

### B.1 Sensitivitas Definisi High-Engagement

Tabel B1 membandingkan lima definisi Y. Definisi utama (E > Q3) menghasilkan 587 kejadian (18,51%); definisi E ≥ Q3 menghasilkan 938 kejadian (29,58%); E ≥ P90 menghasilkan 329 kejadian (10,38%); pemilihan 20% teratas dengan *tie* acak menghasilkan 634 kejadian (19,99%); dan 25% teratas menghasilkan 793 kejadian (25,01%). Untuk dua definisi terakhir, nilai OR dan p adalah median dari 100 penarikan acak, sedangkan rentang 95% menunjukkan variasi antar-penarikan.

**Tabel B1. Uji sensitivitas definisi high-engagement**

| Definisi Y | n (Y = 1) | Proporsi Y = 1 | OR topik Doom | Rentang OR 95% | p topik | OR media | OR panjang teks | AUC |
|---|---|---|---|---|---|---|---|---|
| E > Q3 (utama) | 587 | 18,51% | 0,423 | — | <0,001 | 3,965 | 1,0232 | 0,6775 |
| E ≥ Q3 | 938 | 29,58% | 0,724 | — | <0,001 | 2,585 | 1,0170 | 0,6105 |
| E ≥ P90 | 329 | 10,38% | 0,296 | — | <0,001 | 5,463 | 1,0266 | 0,7308 |
| 20% teratas (tie acak) | 634 | 19,99% | 0,477 | [0,464; 0,482] | <0,001 | 3,529 | 1,0218 | 0,6611 |
| 25% teratas (tie acak) | 793 | 25,01% | 0,611 | [0,592; 0,628] | <0,001 | 2,917 | 1,0189 | 0,6290 |

*Catatan. 'Tie acak' memilih tepat 20% atau 25% unggahan teratas; nilai OR dan p adalah median dari 100 penarikan acak, sedangkan rentang 95% menunjukkan variasi antar-penarikan. Model lain memakai definisi ambang deterministik.*

### B.2 Zero-Inflated Negative Binomial dengan Dispersi Diestimasi

Model ZINB dengan komponen inflasi nol hanya-intersep dan dispersi diestimasi (α = 8,8331) menunjukkan arah yang konsisten untuk topik, media, dan panjang teks. Efek topik Doom Spending tetap negatif dan sangat signifikan (IRR = 0,2349; p < 0,001), media meningkatkan ekspektasi interaksi (IRR = 6,5155; p < 0,001), dan panjang teks meningkatkan ekspektasi interaksi sebesar 1,50% per kata (IRR = 1,0150; p < 0,001). Sentimen positif tidak signifikan (p = 0,8110) dan sentimen negatif juga tidak signifikan (p = 0,1451), sehingga efek sentimen negatif pada model Binomial Negatif dengan α = 1,0 tidak robust.

**Tabel B2. Zero-inflated negative binomial dengan dispersi diestimasi (N = 3.171)**

| Variabel prediktor | β | SE | p | IRR | 95% CI IRR |
|---|---|---|---|---|---|
| Konstanta | +4,0101 | 0,1647 | <0,001 | 55,1520 | [39,9403; 76,1574] |
| X₁: Doom Spending | -1,4485 | 0,1427 | <0,001 | 0,2349 | [0,1776; 0,3107] |
| X₂,Pos: Positif | -0,0405 | 0,1693 | 0,8110 | 0,9603 | [0,6891; 1,3382] |
| X₂,Neg: Negatif | -0,2969 | 0,2037 | 0,1451 | 0,7432 | [0,4985; 1,1078] |
| X₃: Panjang teks | +0,0149 | 0,0045 | <0,001 | 1,0150 | [1,0061; 1,0240] |
| X₄: Media | +1,8742 | 0,1847 | <0,001 | 6,5155 | [4,5369; 9,3571] |

*Catatan. Komponen inflasi nol hanya memuat intersep; koefisien utama ditampilkan. Definisi prediktor mengikuti Tabel 5. Model ini digunakan sebagai uji sensitivitas karena dispersi tidak lagi dikunci pada α = 1,0.*

### B.3 Interpretasi Gabungan

Secara gabungan, tiga temuan robust di seluruh spesifikasi: (1) topik Doom Spending menurunkan peluang/ekspektasi interaksi dibanding Frugal Living; (2) media visual meningkatkan peluang/ekspektasi interaksi; dan (3) panjang teks meningkatkan peluang/ekspektasi interaksi. Efek sentimen tidak robust: nol pada model logit utama, negatif pada Binomial Negatif dengan dispersi tetap, dan tidak signifikan pada ZINB. Karena itu, klaim bahwa “sentimen negatif menurunkan interaksi” tidak boleh dijadikan kesimpulan utama; yang lebih defensible adalah bahwa valensi sentimen tidak cukup untuk menjelaskan keterlibatan setelah topik dan format dikontrol.

## Lampiran C. Reproduksibilitas, Placeholder Gambar, dan Checklist Submission

### C.1 Struktur Repositori

Repositori ini disusun agar dapat dijalankan ulang tanpa notebook interaktif:

```text
frugal-doomspending-article/
├── data/raw/                 # data publik anonim
├── data/annotations/         # template anotasi 20%
├── data/processed/           # dataset analisis
├── src/frugal_doom/          # pipeline modular
├── tests/                    # unit + reproducibility tests
├── figures/                  # gambar publikasi
├── outputs/tables/           # tabel CSV + Markdown
├── docs/paper/paper.md       # sumber naskah
├── docs/paper/STATISTIKA_UAS_revised.docx
├── run_pipeline.py
└── requirements.txt
```

Perintah utama:

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
python run_pipeline.py --build-paper
pytest
```

### C.2 Placeholder Gambar

Gambar 1–6 dihasilkan otomatis oleh pipeline dan tersedia di folder `figures/`. Gambar C1 di bawah ini sengaja disediakan sebagai **placeholder** untuk tangkapan layar contoh unggahan yang perlu dianonimkan sebelum publikasi. Ganti berkas `figures/figure_c1_example_posts.png` dengan tangkapan layar final; jangan menampilkan username, foto profil, atau tautan media.

![Gambar C1. Placeholder contoh unggahan Threads per klaster. Ganti dengan tangkapan layar anonim sebelum publikasi.](figures/figure_c1_example_posts.png)

### C.3 Checklist Sebelum Submit

- [ ] Verifikasi nama, NIM, dosen, program studi, dan institusi pada bagian front matter `paper.md` (sudah diisi untuk Kelompok 4).
- [ ] Selesaikan anotasi 20% sampel oleh dua penilai, hitung Cohen's κ, dan perbarui Bagian 3.2/4.1 serta Tabel terkait.
- [ ] Ganti placeholder Gambar C1 dengan tangkapan layar anonim.
- [ ] Periksa kembali konsistensi angka di abstrak, hasil, tabel, dan kesimpulan setelah perubahan data.
- [ ] Pastikan abstrak berada pada 150–250 kata (versi ini 246 kata untuk abstrak Indonesia dan 249 kata untuk abstrak Inggris).
- [ ] Jalankan `python run_pipeline.py --build-paper` untuk membangun ulang DOCX.
- [ ] Jalankan `pytest` dan pastikan seluruh test lulus.
- [ ] Periksa format DOCX di Word/LibreOffice: tabel tidak terpotong, gambar tidak melebihi margin, dan nomor halaman benar.
- [ ] Perbarui `CITATION.cff`, `README.md`, dan URL repositori GitHub.
- [ ] Jika data mentah dipublikasikan, pastikan tidak ada username/URL profil yang tersisa.
- [ ] Siapkan berkas submission: jurnal PDF + DOCX, dataset mentah dan hasil preprocessing (CSV/XLSX), script scraping, file kerja analisis (Python), dan Tabel D1 kontribusi anggota.
- [ ] Gunakan format nama berkas `UAS_Statistika_Kelompok4_AI-Aldo-Intelligence_Frugal-vs-Doom-Spending`.

## Lampiran D. Kontribusi Anggota Kelompok

**Tabel D1. Kontribusi anggota Kelompok 4 — "AI (Aldo Intelligence)" — Kelas 3TIMA**

| Nama | NIM | Peran |
|---|---|---|
| Jonatan | 2532035 | Koordinator; perancangan penelitian; scraping dan pengumpulan data; analisis statistik; penulisan naskah |
| Kevin Li | 2532042 | Pembersihan dan validasi data; penyusunan tabel; pengecekan hasil analisis |
| Vincent Yongky | 2532039 | Kajian literatur; interpretasi hasil; penyuntingan bahasa dan format sitasi |
| Aldo Kristian | 2532015 | Visualisasi data; dokumentasi reproducibility; pemeriksaan format jurnal dan lampiran |

*Catatan. Pembagian peran bersifat draft dan dapat disesuaikan dengan kesepakatan kelompok sebelum submission. Tabel ini disertakan untuk memenuhi ketentuan tabel kontribusi anggota.*
