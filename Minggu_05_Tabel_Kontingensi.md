# MINGGU 5: ANALISIS TABEL KONTINGENSI

## Mata Kuliah: Pemodelan Statistika (SD234306)
## Institut Teknologi Sepuluh Nopember

---

## 5.1 PENDAHULUAN

### 5.1.1 Data Kategorikal

**Data Kategorikal** adalah data yang berupa kategori/kelas (bukan angka kontinu). Jenis:

- **Nominal**: Tidak ada urutan (jenis kelamin, warna, agama)
- **Ordinal**: Ada urutan bermakna (pendidikan: SD < SMP < SMA < S1)

Analisis data kategorikal berbeda dari regresi (yang menangani data kontinu). Metode utama:
- Tabel Kontingensi (Minggu 5)
- Model Log-Linear (Minggu 6-7)
- Regresi Logistik (Minggu 9)

### 5.1.2 Pengertian Tabel Kontingensi

**Tabel Kontingensi** (Contingency Table / Cross-tabulation) adalah tabel yang menampilkan distribusi frekuensi bersama (joint frequency) dari dua atau lebih variabel kategorikal.

Tabel kontingensi berukuran $I \times J$ memiliki:
- $I$ = jumlah baris (kategori variabel baris)
- $J$ = jumlah kolom (kategori variabel kolom)
- $n_{ij}$ = frekuensi observasi pada sel baris ke-i, kolom ke-j

---

## 5.2 TABEL KONTINGENSI DUA DIMENSI (2 × 2)

### 5.2.1 Struktur Tabel 2 × 2

|  | Kolom 1 ($Y=1$) | Kolom 2 ($Y=2$) | Total Baris |
|--|--|--|--|
| Baris 1 ($X=1$) | $n_{11}$ | $n_{12}$ | $n_{1+}$ |
| Baris 2 ($X=2$) | $n_{21}$ | $n_{22}$ | $n_{2+}$ |
| Total Kolom | $n_{+1}$ | $n_{+2}$ | $n = n_{++}$ |

**Notasi:**
- $n_{ij}$ = frekuensi sel (i, j)
- $n_{i+} = \sum_{j} n_{ij}$ = total marginal baris ke-i
- $n_{+j} = \sum_{i} n_{ij}$ = total marginal kolom ke-j
- $n = n_{++} = \sum_i \sum_j n_{ij}$ = grand total

### 5.2.2 Contoh Tabel 2 × 2

**Studi:** Hubungan antara Merokok dan Kanker Paru-paru

|  | Kanker (+) | Kanker (-) | Total |
|--|--|--|--|
| Merokok | 80 | 120 | 200 |
| Tidak Merokok | 30 | 170 | 200 |
| Total | 110 | 290 | 400 |

### 5.2.3 Probabilitas dalam Tabel Kontingensi

**Probabilitas bersama (joint probability):**
$$\hat{\pi}_{ij} = \frac{n_{ij}}{n}$$

**Probabilitas marginal:**
$$\hat{\pi}_{i+} = \frac{n_{i+}}{n}, \quad \hat{\pi}_{+j} = \frac{n_{+j}}{n}$$

**Probabilitas bersyarat (conditional probability):**
$$\hat{\pi}_{j|i} = P(Y=j | X=i) = \frac{n_{ij}}{n_{i+}}$$

Dari contoh:
- $P(\text{Kanker} | \text{Merokok}) = 80/200 = 0.40$
- $P(\text{Kanker} | \text{Tidak Merokok}) = 30/200 = 0.15$

---

## 5.3 ODDS RATIO (RASIO ODDS)

### 5.3.1 Pengertian Odds

**Odds** adalah rasio probabilitas kejadian terhadap probabilitas tidak terjadi:

$$\text{Odds} = \frac{\pi}{1 - \pi}$$

**Contoh:**
- Odds kanker pada perokok: $\frac{80/200}{120/200} = \frac{80}{120} = \frac{2}{3} = 0.667$
- Odds kanker pada non-perokok: $\frac{30/200}{170/200} = \frac{30}{170} = 0.176$

### 5.3.2 Definisi Odds Ratio

**Odds Ratio (OR)** adalah rasio dari dua odds:

$$OR = \frac{\text{Odds pada kelompok 1}}{\text{Odds pada kelompok 2}} = \frac{\pi_1/(1-\pi_1)}{\pi_2/(1-\pi_2)}$$

Untuk tabel 2 × 2:

$$\boxed{OR = \frac{n_{11} \cdot n_{22}}{n_{12} \cdot n_{21}}}$$

Ini sering disebut **cross-product ratio** (rasio perkalian diagonal).

### 5.3.3 Contoh Perhitungan

$$OR = \frac{80 \times 170}{120 \times 30} = \frac{13600}{3600} = 3.78$$

**Interpretasi:** Odds terkena kanker pada perokok adalah **3.78 kali** odds terkena kanker pada non-perokok.

### 5.3.4 Interpretasi Odds Ratio

| Nilai OR | Interpretasi |
|----------|-------------|
| $OR = 1$ | Tidak ada asosiasi (independen) |
| $OR > 1$ | Asosiasi positif (paparan meningkatkan risiko) |
| $OR < 1$ | Asosiasi negatif (paparan menurunkan risiko) |
| $OR = \infty$ | Asosiasi sempurna |
| $OR = 0$ | Asosiasi sempurna (arah sebaliknya) |

### 5.3.5 Sifat-sifat Odds Ratio

1. $OR \geq 0$ (selalu non-negatif)
2. $OR = 1$ ⟺ independensi
3. **Simetri:** OR baris terhadap kolom = OR kolom terhadap baris
4. **Invariant terhadap transposisi:** OR tabel sama dengan OR tabel yang di-transpose
5. $\ln(OR)$ lebih simetris dan mendekati normal → digunakan untuk inferensi

### 5.3.6 Log Odds Ratio

$$\ln(OR) = \ln(n_{11}) + \ln(n_{22}) - \ln(n_{12}) - \ln(n_{21})$$

**Sifat:**
- Jika independen: $\ln(OR) = 0$
- Distribusi sampling: $\ln(OR)$ mendekati normal untuk n besar

### 5.3.7 Standard Error dan Interval Kepercayaan OR

**Standard Error dari ln(OR):**

$$SE[\ln(OR)] = \sqrt{\frac{1}{n_{11}} + \frac{1}{n_{12}} + \frac{1}{n_{21}} + \frac{1}{n_{22}}}$$

**Interval Kepercayaan $(1-\alpha)100\%$ untuk ln(OR):**

$$\ln(OR) \pm z_{\alpha/2} \cdot SE[\ln(OR)]$$

**Interval Kepercayaan untuk OR:**

$$\exp\left[\ln(OR) \pm z_{\alpha/2} \cdot SE[\ln(OR)]\right]$$

### 5.3.8 Contoh: Interval Kepercayaan 95%

Dari contoh sebelumnya: $OR = 3.78$, $\ln(OR) = \ln(3.78) = 1.33$

$$SE[\ln(OR)] = \sqrt{\frac{1}{80} + \frac{1}{120} + \frac{1}{30} + \frac{1}{170}} = \sqrt{0.0125 + 0.0083 + 0.0333 + 0.0059}$$

$$= \sqrt{0.0600} = 0.245$$

CI 95% untuk $\ln(OR)$: $1.33 \pm 1.96(0.245) = (0.850, 1.810)$

CI 95% untuk $OR$: $(e^{0.850}, e^{1.810}) = (2.34, 6.11)$

**Interpretasi:** Dengan kepercayaan 95%, OR antara 2.34 dan 6.11. Karena interval tidak mengandung 1, maka hubungan signifikan.

---

## 5.4 RELATIVE RISK (RISIKO RELATIF)

### 5.4.1 Definisi

**Relative Risk (RR)** adalah rasio probabilitas (risiko) kejadian pada kelompok terpapar dibanding kelompok tidak terpapar:

$$\boxed{RR = \frac{\pi_1}{\pi_2} = \frac{n_{11}/n_{1+}}{n_{21}/n_{2+}}}$$

### 5.4.2 Contoh Perhitungan

$$RR = \frac{80/200}{30/200} = \frac{0.40}{0.15} = 2.67$$

**Interpretasi:** Risiko kanker pada perokok adalah **2.67 kali** risiko kanker pada non-perokok.

### 5.4.3 Perbedaan OR dan RR

| Aspek | Odds Ratio (OR) | Relative Risk (RR) |
|-------|----------------|-------------------|
| Definisi | Rasio odds | Rasio probabilitas |
| Studi yang sesuai | Case-control, Cross-sectional, Cohort | Cohort, RCT |
| Nilai | Selalu bisa dihitung | Hanya jika desain prospektif |
| Besarnya | Selalu lebih jauh dari 1 dibanding RR | Lebih dekat ke 1 |
| Simetri | Simetris | Tidak simetris |

**Kapan OR ≈ RR?** Ketika kejadian **jarang** (prevalensi rendah, < 10%). Ini disebut **rare disease assumption**.

### 5.4.4 Standard Error dan CI untuk RR

$$SE[\ln(RR)] = \sqrt{\frac{1}{n_{11}} - \frac{1}{n_{1+}} + \frac{1}{n_{21}} - \frac{1}{n_{2+}}}$$

CI $(1-\alpha)100\%$ untuk RR:

$$\exp\left[\ln(RR) \pm z_{\alpha/2} \cdot SE[\ln(RR)]\right]$$

### 5.4.5 Contoh

$\ln(RR) = \ln(2.67) = 0.982$

$$SE[\ln(RR)] = \sqrt{\frac{1}{80} - \frac{1}{200} + \frac{1}{30} - \frac{1}{200}} = \sqrt{0.0125 - 0.005 + 0.0333 - 0.005}$$

$$= \sqrt{0.0358} = 0.189$$

CI 95%: $\exp(0.982 \pm 1.96 \times 0.189) = \exp(0.612, 1.353) = (1.84, 3.87)$

---

## 5.5 UKURAN ASOSIASI LAINNYA

### 5.5.1 Difference of Proportions (Risk Difference)

$$RD = \pi_1 - \pi_2 = \frac{n_{11}}{n_{1+}} - \frac{n_{21}}{n_{2+}}$$

Contoh: $RD = 0.40 - 0.15 = 0.25$

**Interpretasi:** Proporsi kanker pada perokok 25 poin persentase lebih tinggi dari non-perokok.

$$SE(RD) = \sqrt{\frac{\hat{\pi}_1(1-\hat{\pi}_1)}{n_{1+}} + \frac{\hat{\pi}_2(1-\hat{\pi}_2)}{n_{2+}}}$$

### 5.5.2 Number Needed to Treat/Harm (NNT/NNH)

$$NNT = \frac{1}{|RD|}$$

Contoh: $NNT = 1/0.25 = 4$. Artinya setiap 4 perokok, diperkirakan 1 terkena kanker yang tidak akan terjadi jika mereka tidak merokok.

---

## 5.6 UJI INDEPENDENSI

### 5.6.1 Hipotesis

$$H_0: \pi_{ij} = \pi_{i+} \cdot \pi_{+j} \text{ untuk semua } i, j \quad \text{(X dan Y independen)}$$
$$H_1: \text{minimal ada satu pasang } (i,j) \text{ dimana } \pi_{ij} \neq \pi_{i+} \cdot \pi_{+j}$$

Equivalen dengan:
$$H_0: \pi_{j|i} = \pi_{+j} \text{ untuk semua } i \quad \text{(distribusi bersyarat sama)}$$

### 5.6.2 Frekuensi Harapan (Expected Frequency)

Jika $H_0$ benar (independen), frekuensi harapan sel (i,j):

$$\boxed{E_{ij} = \hat{m}_{ij} = \frac{n_{i+} \cdot n_{+j}}{n}}$$

**Contoh:**

$E_{11} = \frac{200 \times 110}{400} = 55$

$E_{12} = \frac{200 \times 290}{400} = 145$

$E_{21} = \frac{200 \times 110}{400} = 55$

$E_{22} = \frac{200 \times 290}{400} = 145$

Tabel Expected:

|  | Kanker (+) | Kanker (-) | Total |
|--|--|--|--|
| Merokok | 55 | 145 | 200 |
| Tidak Merokok | 55 | 145 | 200 |
| Total | 110 | 290 | 400 |

---

## 5.7 UJI CHI-SQUARE (PEARSON)

### 5.7.1 Statistik Uji

$$\boxed{\chi^2 = \sum_{i=1}^{I}\sum_{j=1}^{J} \frac{(n_{ij} - E_{ij})^2}{E_{ij}}}$$

Di bawah $H_0$ (untuk n besar): $\chi^2 \sim \chi^2_{(I-1)(J-1)}$

### 5.7.2 Derajat Bebas

$$df = (I-1)(J-1)$$

Untuk tabel 2×2: $df = (2-1)(2-1) = 1$

### 5.7.3 Aturan Keputusan

Tolak $H_0$ jika $\chi^2_{hitung} > \chi^2_{\alpha, df}$ atau p-value < α

### 5.7.4 Contoh Perhitungan

$$\chi^2 = \frac{(80-55)^2}{55} + \frac{(120-145)^2}{145} + \frac{(30-55)^2}{55} + \frac{(170-145)^2}{145}$$

$$= \frac{625}{55} + \frac{625}{145} + \frac{625}{55} + \frac{625}{145}$$

$$= 11.364 + 4.310 + 11.364 + 4.310 = 31.348$$

Dengan $df = 1$ dan $\chi^2_{0.05, 1} = 3.841$:

Karena $31.348 > 3.841$, **tolak H₀** → ada hubungan signifikan antara merokok dan kanker.

### 5.7.5 Syarat Penggunaan Chi-Square

- Semua $E_{ij} \geq 5$ (aturan Cochran)
- Jika ada $E_{ij} < 5$, gunakan:
  - Koreksi Yates (untuk 2×2)
  - Fisher's Exact Test (untuk n kecil)
  - Gabungkan kategori

---

## 5.8 UJI LIKELIHOOD RATIO (G²)

### 5.8.1 Statistik Uji

$$\boxed{G^2 = 2\sum_{i=1}^{I}\sum_{j=1}^{J} n_{ij} \ln\left(\frac{n_{ij}}{E_{ij}}\right)}$$

Di bawah $H_0$: $G^2 \sim \chi^2_{(I-1)(J-1)}$ (asymptotik)

### 5.8.2 Contoh Perhitungan

$$G^2 = 2\left[80\ln\frac{80}{55} + 120\ln\frac{120}{145} + 30\ln\frac{30}{55} + 170\ln\frac{170}{145}\right]$$

$$= 2[80(0.374) + 120(-0.189) + 30(-0.607) + 170(0.159)]$$

$$= 2[29.92 - 22.68 - 18.21 + 27.03]$$

$$= 2[16.06] = 32.12$$

### 5.8.3 Perbandingan χ² dan G²

| Aspek | Chi-Square (χ²) | Likelihood Ratio (G²) |
|-------|----------------|---------------------|
| Formula | $\sum(O-E)^2/E$ | $2\sum O \ln(O/E)$ |
| Nama lain | Pearson Chi-Square | Deviance |
| Dapat didekomposisi | Tidak | Ya (additive) |
| Untuk model log-linear | Kurang umum | Lebih disukai |
| Akurasi approksimasi | Sedikit lebih baik untuk n sedang | Kurang baik jika ada sel kecil |

**Catatan penting:** $G^2$ bersifat **additif** (deviasi bisa didekomposisi), sehingga sangat berguna dalam model log-linear (Minggu 6-7).

---

## 5.9 UJI FISHER'S EXACT TEST

### 5.9.1 Kapan Digunakan

- Ukuran sampel kecil ($n < 20$)
- Ada sel dengan $E_{ij} < 5$
- Khusus untuk tabel 2 × 2

### 5.9.2 Prinsip

Menghitung **probabilitas eksak** dari konfigurasi tabel yang diamati (dan yang lebih ekstrem) menggunakan distribusi hypergeometrik.

### 5.9.3 Formula

Untuk tabel 2×2 dengan marginal tetap:

$$P = \frac{\binom{n_{1+}}{n_{11}} \binom{n_{2+}}{n_{21}}}{\binom{n}{n_{+1}}} = \frac{n_{1+}! \cdot n_{2+}! \cdot n_{+1}! \cdot n_{+2}!}{n! \cdot n_{11}! \cdot n_{12}! \cdot n_{21}! \cdot n_{22}!}$$

### 5.9.4 Contoh

|  | Sakit | Sehat | Total |
|--|--|--|--|
| Obat A | 1 | 9 | 10 |
| Obat B | 4 | 6 | 10 |
| Total | 5 | 15 | 20 |

$$P = \frac{10! \cdot 10! \cdot 5! \cdot 15!}{20! \cdot 1! \cdot 9! \cdot 4! \cdot 6!}$$

Hitung P untuk konfigurasi ini dan yang lebih ekstrem (n₁₁ = 0), lalu jumlahkan untuk mendapat p-value satu sisi.

### 5.9.5 P-value Fisher (Two-tailed)

P-value = jumlah probabilitas semua konfigurasi yang memiliki $P \leq P_{\text{observed}}$.

---

## 5.10 UJI MCNEMAR (Data Berpasangan)

### 5.10.1 Kapan Digunakan

Untuk data **berpasangan/matched** (before-after, matched case-control):
- Pasangan subjek yang di-match
- Pengukuran sebelum dan sesudah pada subjek yang sama

### 5.10.2 Struktur Tabel

|  | Sesudah (+) | Sesudah (-) |
|--|--|--|
| Sebelum (+) | $a$ | $b$ |
| Sebelum (-) | $c$ | $d$ |

- $a$ = positif → positif (concordant +)
- $d$ = negatif → negatif (concordant -)
- $b$ = positif → negatif (discordant)
- $c$ = negatif → positif (discordant)

### 5.10.3 Hipotesis

$$H_0: \pi_b = \pi_c \quad \text{(probabilitas berubah + ke - sama dengan - ke +)}$$
$$H_1: \pi_b \neq \pi_c$$

Equivalen: $H_0: P(\text{Sebelum}=+) = P(\text{Sesudah}=+)$ (marginal homogeneity)

### 5.10.4 Statistik Uji

$$\boxed{\chi^2_{McNemar} = \frac{(b - c)^2}{b + c}}$$

Di bawah $H_0$: $\chi^2_{McNemar} \sim \chi^2_1$

**Dengan koreksi kontinuitas (Yates):**

$$\chi^2_{McNemar} = \frac{(|b - c| - 1)^2}{b + c}$$

### 5.10.5 Contoh

Studi: Efek pelatihan terhadap kelulusan ujian (100 mahasiswa)

|  | Sesudah: Lulus | Sesudah: Tidak Lulus |
|--|--|--|
| Sebelum: Lulus | 40 | 5 |
| Sebelum: Tidak Lulus | 25 | 30 |

Hanya sel discordant yang relevan: $b = 5$, $c = 25$

$$\chi^2_{McNemar} = \frac{(5-25)^2}{5+25} = \frac{400}{30} = 13.33$$

Karena $13.33 > 3.841 = \chi^2_{0.05,1}$, **tolak H₀** → ada perbedaan signifikan (pelatihan efektif).

### 5.10.6 Odds Ratio untuk Data Berpasangan

$$OR_{McNemar} = \frac{b}{c} = \frac{5}{25} = 0.2$$

atau $\frac{c}{b} = 5$ (odds berubah dari tidak lulus ke lulus adalah 5 kali odds berubah dari lulus ke tidak lulus).

---

## 5.11 TABEL KONTINGENSI TIGA DIMENSI (I × J × K)

### 5.11.1 Pengertian

Tabel tiga dimensi melibatkan tiga variabel kategorikal:
- Variabel X (baris): $I$ kategori
- Variabel Y (kolom): $J$ kategori
- Variabel Z (layer/strata): $K$ kategori

Notasi: $n_{ijk}$ = frekuensi sel (i, j, k)

### 5.11.2 Contoh: Merokok, Kanker, dan Usia

**Strata 1: Usia < 50**

|  | Kanker (+) | Kanker (-) | Total |
|--|--|--|--|
| Merokok | 30 | 70 | 100 |
| Tidak Merokok | 10 | 90 | 100 |
| Total | 40 | 160 | 200 |

$OR_1 = \frac{30 \times 90}{70 \times 10} = \frac{2700}{700} = 3.86$

**Strata 2: Usia ≥ 50**

|  | Kanker (+) | Kanker (-) | Total |
|--|--|--|--|
| Merokok | 50 | 50 | 100 |
| Tidak Merokok | 20 | 80 | 100 |
| Total | 70 | 130 | 200 |

$OR_2 = \frac{50 \times 80}{50 \times 20} = \frac{4000}{1000} = 4.00$

### 5.11.3 Simpson's Paradox

Fenomena dimana arah asosiasi di tabel marginal (gabungan) **berbeda** dengan arah asosiasi di setiap strata. Ini terjadi karena variabel ketiga (confounder) mempengaruhi hubungan.

**Solusi:** Selalu analisis per strata sebelum menggabungkan.

### 5.11.4 Homogenitas Odds Ratio Antar Strata

Uji apakah OR sama di semua strata:

$$H_0: OR_1 = OR_2 = ... = OR_K$$
$$H_1: \text{minimal ada satu } OR_k \text{ berbeda}$$

**Uji Breslow-Day:**

$$\chi^2_{BD} = \sum_{k=1}^{K} \frac{(n_{11k} - \hat{E}_{11k})^2}{\hat{V}_{11k}}$$

dimana $\hat{E}_{11k}$ dan $\hat{V}_{11k}$ dihitung dengan asumsi common OR.

Di bawah $H_0$: $\chi^2_{BD} \sim \chi^2_{K-1}$

---

## 5.12 ODDS RATIO GABUNGAN: MANTEL-HAENSZEL

### 5.12.1 Pengertian

Jika OR homogen antar strata ($H_0$ Breslow-Day tidak ditolak), gunakan estimator gabungan **Mantel-Haenszel**:

$$\boxed{OR_{MH} = \frac{\sum_{k=1}^{K} \frac{n_{11k} \cdot n_{22k}}{n_{++k}}}{\sum_{k=1}^{K} \frac{n_{12k} \cdot n_{21k}}{n_{++k}}}}$$

### 5.12.2 Contoh Perhitungan

$$OR_{MH} = \frac{\frac{30 \times 90}{200} + \frac{50 \times 80}{200}}{\frac{70 \times 10}{200} + \frac{50 \times 20}{200}} = \frac{\frac{2700}{200} + \frac{4000}{200}}{\frac{700}{200} + \frac{1000}{200}}$$

$$= \frac{13.5 + 20.0}{3.5 + 5.0} = \frac{33.5}{8.5} = 3.94$$

### 5.12.3 Uji Mantel-Haenszel (Cochran-Mantel-Haenszel Test)

Menguji independensi bersyarat (setelah mengontrol variabel strata):

$$H_0: OR_1 = OR_2 = ... = OR_K = 1 \quad \text{(independen di semua strata)}$$

**Statistik CMH:**

$$\chi^2_{MH} = \frac{\left[\sum_{k=1}^{K}(n_{11k} - E_{11k})\right]^2}{\sum_{k=1}^{K} V_{11k}}$$

dimana:
$$E_{11k} = \frac{n_{1+k} \cdot n_{+1k}}{n_{++k}}$$

$$V_{11k} = \frac{n_{1+k} \cdot n_{2+k} \cdot n_{+1k} \cdot n_{+2k}}{n_{++k}^2(n_{++k}-1)}$$

Di bawah $H_0$: $\chi^2_{MH} \sim \chi^2_1$

### 5.12.4 Contoh Perhitungan CMH

**Strata 1:**
$E_{111} = \frac{100 \times 40}{200} = 20$

$V_{111} = \frac{100 \times 100 \times 40 \times 160}{200^2 \times 199} = \frac{64000000}{7960000} = 8.040$

**Strata 2:**
$E_{112} = \frac{100 \times 70}{200} = 35$

$V_{112} = \frac{100 \times 100 \times 70 \times 130}{200^2 \times 199} = \frac{91000000}{7960000} = 11.432$

$$\chi^2_{MH} = \frac{[(30-20) + (50-35)]^2}{8.040 + 11.432} = \frac{(10+15)^2}{19.472} = \frac{625}{19.472} = 32.11$$

Karena $32.11 > 3.841$, **tolak H₀** → ada hubungan signifikan antara merokok dan kanker setelah mengontrol usia.

---

## 5.13 TABEL I × J (UMUM)

### 5.13.1 Struktur Tabel I × J

|  | $Y=1$ | $Y=2$ | ... | $Y=J$ | Total |
|--|--|--|--|--|--|
| $X=1$ | $n_{11}$ | $n_{12}$ | ... | $n_{1J}$ | $n_{1+}$ |
| $X=2$ | $n_{21}$ | $n_{22}$ | ... | $n_{2J}$ | $n_{2+}$ |
| ⋮ | ⋮ | ⋮ | ⋱ | ⋮ | ⋮ |
| $X=I$ | $n_{I1}$ | $n_{I2}$ | ... | $n_{IJ}$ | $n_{I+}$ |
| Total | $n_{+1}$ | $n_{+2}$ | ... | $n_{+J}$ | $n$ |

### 5.13.2 Uji Independensi Chi-Square (I × J)

$$\chi^2 = \sum_{i=1}^{I}\sum_{j=1}^{J}\frac{(n_{ij} - E_{ij})^2}{E_{ij}}, \quad E_{ij} = \frac{n_{i+} \cdot n_{+j}}{n}$$

$df = (I-1)(J-1)$

### 5.13.3 Odds Ratio untuk Tabel I × J

Untuk tabel lebih besar dari 2×2, ada $\binom{I}{2}\binom{J}{2}$ local odds ratio.

**Local Odds Ratio** (untuk sel bersebelahan):

$$\theta_{ij} = \frac{n_{ij} \cdot n_{i+1,j+1}}{n_{i,j+1} \cdot n_{i+1,j}}$$

Jumlah local OR yang independen: $(I-1)(J-1)$ → sama dengan derajat bebas!

---

## 5.14 KOREKSI YATES (CONTINUITY CORRECTION)

### 5.14.1 Formula (untuk tabel 2×2)

$$\chi^2_{Yates} = \sum_{i}\sum_{j} \frac{(|n_{ij} - E_{ij}| - 0.5)^2}{E_{ij}}$$

Atau equivalen:

$$\chi^2_{Yates} = \frac{n(|n_{11}n_{22} - n_{12}n_{21}| - n/2)^2}{n_{1+} \cdot n_{2+} \cdot n_{+1} \cdot n_{+2}}$$

### 5.14.2 Kapan Digunakan

- Tabel 2×2 dengan $n$ relatif kecil
- Koreksi karena distribusi diskrit didekati oleh chi-square (kontinu)
- Tidak diperlukan jika semua $E_{ij} > 10$

---

## 5.15 UKURAN KEKUATAN ASOSIASI

### 5.15.1 Koefisien Phi (untuk 2×2)

$$\phi = \sqrt{\frac{\chi^2}{n}}$$

Range: $0 \leq \phi \leq 1$. Hubungan dengan OR: $\phi$ kecil bisa diperoleh dari OR besar jika marginal sangat skewed.

### 5.15.2 Koefisien Kontigensi (C)

$$C = \sqrt{\frac{\chi^2}{\chi^2 + n}}$$

Range: $0 \leq C < 1$ (tidak pernah mencapai 1, tergantung dimensi tabel)

### 5.15.3 Cramér's V

$$V = \sqrt{\frac{\chi^2}{n \cdot \min(I-1, J-1)}}$$

Range: $0 \leq V \leq 1$. Berlaku untuk tabel ukuran apapun.

---

## 5.16 RINGKASAN RUMUS PENTING

| No | Rumus | Keterangan |
|----|-------|-----------|
| 1 | $OR = \frac{n_{11} n_{22}}{n_{12} n_{21}}$ | Odds Ratio |
| 2 | $RR = \frac{n_{11}/n_{1+}}{n_{21}/n_{2+}}$ | Relative Risk |
| 3 | $E_{ij} = \frac{n_{i+} \cdot n_{+j}}{n}$ | Expected frequency |
| 4 | $\chi^2 = \sum\frac{(O-E)^2}{E}$ | Pearson Chi-Square |
| 5 | $G^2 = 2\sum O\ln(O/E)$ | Likelihood Ratio |
| 6 | $SE[\ln(OR)] = \sqrt{1/n_{11}+1/n_{12}+1/n_{21}+1/n_{22}}$ | SE dari log OR |
| 7 | $\chi^2_{McNemar} = (b-c)^2/(b+c)$ | Uji McNemar |
| 8 | $OR_{MH} = \frac{\sum n_{11k}n_{22k}/n_{++k}}{\sum n_{12k}n_{21k}/n_{++k}}$ | Mantel-Haenszel OR |
| 9 | $df = (I-1)(J-1)$ | Derajat bebas |
| 10 | $V = \sqrt{\chi^2/[n\min(I-1,J-1)]}$ | Cramér's V |

---

## LATIHAN

1. Dalam suatu studi kohort diperoleh data:

|  | Penyakit (+) | Penyakit (-) | Total |
|--|--|--|--|
| Terpapar | 40 | 160 | 200 |
| Tidak Terpapar | 15 | 285 | 300 |

   a) Hitung OR, RR, dan RD
   b) Hitung interval kepercayaan 95% untuk OR
   c) Lakukan uji chi-square pada α = 0.05
   d) Hitung likelihood ratio G²

2. Pada studi case-control bertingkat (stratified), diperoleh:

   **Strata 1 (Usia muda):** OR₁ = 2.5, $n_{11}=10, n_{12}=20, n_{21}=15, n_{22}=55$
   **Strata 2 (Usia tua):** OR₂ = 2.8, $n_{11}=25, n_{12}=25, n_{21}=10, n_{22}=40$

   a) Hitung $OR_{MH}$
   b) Lakukan uji CMH

3. Data sebelum-sesudah pelatihan:

|  | Sesudah: Kompeten | Sesudah: Belum |
|--|--|--|
| Sebelum: Kompeten | 50 | 8 |
| Sebelum: Belum | 22 | 20 |

   Lakukan uji McNemar dan interpretasikan.

4. Jelaskan Simpson's Paradox dan berikan contoh numerik.

5. Kapan sebaiknya menggunakan Fisher's Exact Test daripada Chi-Square Test? Berikan kriterianya.

---

*Referensi:*
- *Alan Agresti, Categorical Data Analysis. Hoboken, New Jersey: A John Wiley & Sons, Inc, 2013. Bab 2.*
- *Alan Agresti, An Introduction to Categorical Data Analysis. Hoboken, New Jersey: John Wiley & Sons, Inc, 2007. Bab 2.*
