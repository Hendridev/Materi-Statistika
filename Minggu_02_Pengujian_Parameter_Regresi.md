# MINGGU 2: PENGUJIAN PARAMETER MODEL REGRESI LINIER BERGANDA

## Mata Kuliah: Pemodelan Statistika (SD234306)
## Institut Teknologi Sepuluh Nopember

---

## 2.1 PENDAHULUAN

Setelah memperoleh model regresi $\hat{Y} = \hat{\beta}_0 + \hat{\beta}_1 X_1 + ... + \hat{\beta}_p X_p$, langkah selanjutnya adalah:

1. **Menguji signifikansi model** secara keseluruhan (uji serentak/simultan)
2. **Menguji signifikansi parameter** secara individu (uji parsial)
3. **Mengevaluasi asumsi error** (analisis residual)

Pengujian ini penting untuk memastikan bahwa model yang dibentuk memang memiliki hubungan yang bermakna secara statistik.

---

## 2.2 TABEL ANOVA (Analysis of Variance) PENDEKATAN MATRIKS

### 2.2.1 Dekomposisi Jumlah Kuadrat

Dari Minggu 1, kita telah mengetahui:

$$SST = SSR + SSE$$

Dalam notasi matriks:

$$\underbrace{\mathbf{Y}'\mathbf{Y} - n\bar{Y}^2}_{SST} = \underbrace{\hat{\boldsymbol{\beta}}'\mathbf{X}'\mathbf{Y} - n\bar{Y}^2}_{SSR} + \underbrace{\mathbf{Y}'\mathbf{Y} - \hat{\boldsymbol{\beta}}'\mathbf{X}'\mathbf{Y}}_{SSE}$$

**Pembuktian melalui dekomposisi model:**

$$\mathbf{Y} - \bar{Y}\mathbf{1} = (\hat{\mathbf{Y}} - \bar{Y}\mathbf{1}) + (\mathbf{Y} - \hat{\mathbf{Y}})$$

Kuadratkan kedua ruas (inner product):

$$(\mathbf{Y} - \bar{Y}\mathbf{1})'(\mathbf{Y} - \bar{Y}\mathbf{1}) = (\hat{\mathbf{Y}} - \bar{Y}\mathbf{1})'(\hat{\mathbf{Y}} - \bar{Y}\mathbf{1}) + (\mathbf{Y} - \hat{\mathbf{Y}})'(\mathbf{Y} - \hat{\mathbf{Y}})$$

Cross product = 0 karena $(\hat{\mathbf{Y}} - \bar{Y}\mathbf{1})'(\mathbf{Y} - \hat{\mathbf{Y}}) = 0$ (residual ortogonal terhadap fitted values).

### 2.2.2 Derajat Bebas (Degrees of Freedom)

| Sumber | df |
|--------|-----|
| Regresi (SSR) | p |
| Error (SSE) | n - p - 1 |
| Total (SST) | n - 1 |

Dimana:
- n = jumlah pengamatan
- p = jumlah variabel prediktor

### 2.2.3 Mean Square (Kuadrat Tengah)

$$MSR = \frac{SSR}{p}$$

$$MSE = \frac{SSE}{n - p - 1}$$

**Catatan:** $MSE = \hat{\sigma}^2$ adalah estimator tak bias untuk $\sigma^2$.

### 2.2.4 Tabel ANOVA Lengkap

| Sumber Variasi | df | Sum of Squares (SS) | Mean Square (MS) | F-hitung |
|----------------|-----|---------------------|-------------------|----------|
| Regresi | p | $SSR = \hat{\boldsymbol{\beta}}'\mathbf{X}'\mathbf{Y} - n\bar{Y}^2$ | $MSR = SSR/p$ | $F = MSR/MSE$ |
| Error (Residual) | n-p-1 | $SSE = \mathbf{Y}'\mathbf{Y} - \hat{\boldsymbol{\beta}}'\mathbf{X}'\mathbf{Y}$ | $MSE = SSE/(n-p-1)$ | |
| Total | n-1 | $SST = \mathbf{Y}'\mathbf{Y} - n\bar{Y}^2$ | | |

### 2.2.5 Perhitungan dengan Matriks (Contoh)

Dari contoh Minggu 1 dengan data 6 pengamatan, 2 prediktor:

$$\mathbf{Y}'\mathbf{Y} = 5^2 + 8^2 + 9^2 + 12^2 + 14^2 + 16^2 = 746$$

$$n\bar{Y}^2 = 6 \times \left(\frac{64}{6}\right)^2 = 6 \times (10.667)^2 = 682.667$$

$$SST = 746 - 682.667 = 63.333$$

$$\hat{\boldsymbol{\beta}}'\mathbf{X}'\mathbf{Y} \text{ dihitung dari hasil estimasi minggu lalu}$$

$$SSR = \hat{\boldsymbol{\beta}}'\mathbf{X}'\mathbf{Y} - n\bar{Y}^2$$

$$SSE = \mathbf{Y}'\mathbf{Y} - \hat{\boldsymbol{\beta}}'\mathbf{X}'\mathbf{Y}$$

---

## 2.3 UJI SERENTAK (SIMULTAN) - UJI F

### 2.3.1 Tujuan

Menguji apakah **semua variabel prediktor secara bersama-sama** berpengaruh signifikan terhadap variabel respon.

### 2.3.2 Hipotesis

$$H_0: \beta_1 = \beta_2 = ... = \beta_p = 0 \text{ (semua prediktor tidak berpengaruh)}$$

$$H_1: \text{minimal ada satu } \beta_j \neq 0, \quad j = 1, 2, ..., p$$

### 2.3.3 Statistik Uji

$$F_{hitung} = \frac{MSR}{MSE} = \frac{SSR/p}{SSE/(n-p-1)}$$

Di bawah $H_0$: $F_{hitung} \sim F_{p, \; n-p-1}$

### 2.3.4 Daerah Penolakan

Tolak $H_0$ jika:

$$F_{hitung} > F_{\alpha; \; p, \; n-p-1}$$

atau jika p-value < α

### 2.3.5 Interpretasi

- **Tolak H₀**: Model regresi signifikan → minimal ada satu prediktor yang berpengaruh terhadap Y
- **Gagal Tolak H₀**: Model tidak signifikan → tidak ada prediktor yang berpengaruh

### 2.3.6 Hubungan F dengan R²

$$F = \frac{R^2 / p}{(1 - R^2)/(n - p - 1)}$$

Semakin besar $R^2$, semakin besar $F_{hitung}$, semakin signifikan model.

---

## 2.4 UJI PARSIAL - UJI t

### 2.4.1 Tujuan

Menguji apakah **masing-masing variabel prediktor secara individual** berpengaruh signifikan terhadap variabel respon, dengan mengontrol pengaruh variabel lain.

### 2.4.2 Hipotesis

Untuk parameter $\beta_j$ (j = 0, 1, 2, ..., p):

$$H_0: \beta_j = 0 \text{ (prediktor } X_j \text{ tidak berpengaruh)}$$

$$H_1: \beta_j \neq 0 \text{ (prediktor } X_j \text{ berpengaruh)}$$

### 2.4.3 Statistik Uji

$$t_{hitung} = \frac{\hat{\beta}_j}{SE(\hat{\beta}_j)} = \frac{\hat{\beta}_j}{\sqrt{MSE \cdot c_{jj}}}$$

Dimana:
- $SE(\hat{\beta}_j) = \sqrt{Var(\hat{\beta}_j)}$
- $c_{jj}$ = elemen diagonal ke-j dari matriks $(\mathbf{X}'\mathbf{X})^{-1}$
- $Var(\hat{\beta}_j) = \sigma^2 \cdot c_{jj}$, diestimasi oleh $MSE \cdot c_{jj}$

Di bawah $H_0$: $t_{hitung} \sim t_{n-p-1}$

### 2.4.4 Matriks Variansi-Kovariansi Estimator

$$Var(\hat{\boldsymbol{\beta}}) = \sigma^2 (\mathbf{X}'\mathbf{X})^{-1} = \sigma^2 \begin{pmatrix} c_{00} & c_{01} & \cdots & c_{0p} \\ c_{10} & c_{11} & \cdots & c_{1p} \\ \vdots & \vdots & \ddots & \vdots \\ c_{p0} & c_{p1} & \cdots & c_{pp} \end{pmatrix}$$

- Elemen diagonal $c_{jj}$: variansi $\hat{\beta}_j$ (dibagi $\sigma^2$)
- Elemen off-diagonal $c_{jk}$: kovariansi antara $\hat{\beta}_j$ dan $\hat{\beta}_k$ (dibagi $\sigma^2$)

### 2.4.5 Daerah Penolakan (Two-tailed)

Tolak $H_0$ jika:

$$|t_{hitung}| > t_{\alpha/2; \; n-p-1}$$

atau jika p-value < α

### 2.4.6 Contoh Perhitungan

Misalkan dari hasil estimasi:
- $\hat{\beta}_1 = 1.85$
- $MSE = 0.75$
- $c_{11} = 0.12$ (elemen diagonal ke-2 dari $(X'X)^{-1}$, karena indeks mulai dari 0)

Maka:

$$SE(\hat{\beta}_1) = \sqrt{0.75 \times 0.12} = \sqrt{0.09} = 0.3$$

$$t_{hitung} = \frac{1.85}{0.3} = 6.167$$

Dengan df = n - p - 1 = 6 - 2 - 1 = 3, dan $t_{0.025; 3} = 3.182$

Karena $|6.167| > 3.182$, maka **tolak H₀** → $X_1$ berpengaruh signifikan.

---

## 2.5 INTERVAL KEPERCAYAAN PARAMETER

### 2.5.1 Interval Kepercayaan untuk $\beta_j$

Interval kepercayaan $(1-\alpha)100\%$ untuk $\beta_j$:

$$\hat{\beta}_j \pm t_{\alpha/2; \; n-p-1} \cdot SE(\hat{\beta}_j)$$

$$\hat{\beta}_j \pm t_{\alpha/2; \; n-p-1} \cdot \sqrt{MSE \cdot c_{jj}}$$

### 2.5.2 Interpretasi

Jika interval kepercayaan **tidak mengandung nol**, maka $\beta_j$ signifikan berbeda dari nol pada tingkat kepercayaan $(1-\alpha)100\%$.

---

## 2.6 UJI SECARA UMUM (General Linear Test)

### 2.6.1 Konsep Extra Sum of Squares

Digunakan untuk menguji kontribusi tambahan sekelompok variabel prediktor.

**Model Penuh (Full Model):** semua p prediktor
$$Y = \beta_0 + \beta_1 X_1 + ... + \beta_p X_p + \varepsilon \quad \rightarrow SSE_F, \; df_F = n-p-1$$

**Model Tereduksi (Reduced Model):** hanya q prediktor pertama ($q < p$)
$$Y = \beta_0 + \beta_1 X_1 + ... + \beta_q X_q + \varepsilon \quad \rightarrow SSE_R, \; df_R = n-q-1$$

### 2.6.2 Hipotesis

$$H_0: \beta_{q+1} = \beta_{q+2} = ... = \beta_p = 0$$

$$H_1: \text{minimal ada satu } \beta_j \neq 0, \quad j = q+1, ..., p$$

### 2.6.3 Statistik Uji

$$F = \frac{(SSE_R - SSE_F)/(df_R - df_F)}{SSE_F / df_F} = \frac{(SSE_R - SSE_F)/(p - q)}{MSE_F}$$

Di bawah $H_0$: $F \sim F_{p-q, \; n-p-1}$

### 2.6.4 Interpretasi

- $SSE_R - SSE_F$ = pengurangan error karena menambah variabel $X_{q+1}, ..., X_p$
- Jika pengurangan ini signifikan (F besar), maka variabel tambahan tersebut berguna

---

## 2.7 ANALISIS RESIDUAL (EVALUASI ASUMSI ERROR)

### 2.7.1 Tujuan Analisis Residual

Memeriksa apakah asumsi model terpenuhi:
1. Linearitas
2. Independensi error
3. Homoskedastisitas (variansi konstan)
4. Normalitas error

### 2.7.2 Jenis-Jenis Residual

**a) Residual Biasa (Ordinary Residual):**

$$e_i = Y_i - \hat{Y}_i$$

**b) Standardized Residual:**

$$d_i = \frac{e_i}{\sqrt{MSE}}$$

**c) Studentized Residual (Internal):**

$$r_i = \frac{e_i}{\sqrt{MSE(1 - h_{ii})}}$$

dimana $h_{ii}$ = elemen diagonal ke-i dari Hat Matrix $\mathbf{H}$.

**d) Studentized Deleted Residual (External):**

$$t_i = \frac{e_i}{\sqrt{MSE_{(i)}(1 - h_{ii})}} = r_i \sqrt{\frac{n-p-2}{n-p-1 - r_i^2}}$$

dimana $MSE_{(i)}$ = MSE dihitung tanpa pengamatan ke-i.

$t_i$ mengikuti distribusi $t_{n-p-2}$ dan digunakan untuk deteksi **outlier**.

### 2.7.3 Pemeriksaan Asumsi Secara Visual

#### A. Plot Residual vs Fitted Values ($e_i$ vs $\hat{Y}_i$)

| Pola | Indikasi |
|------|----------|
| Acak tersebar merata | Asumsi terpenuhi ✓ |
| Pola melengkung (kuadratik) | Hubungan non-linier |
| Pola corong/terompet (membesar) | Heteroskedastisitas |
| Pola corong terbalik (mengecil) | Heteroskedastisitas |

#### B. Plot Residual vs Variabel Prediktor ($e_i$ vs $X_j$)

Memeriksa apakah ada hubungan yang belum tertangkap model.

#### C. Normal Probability Plot (Q-Q Plot)

- Jika residual berdistribusi normal → titik-titik membentuk garis lurus
- Penyimpangan dari garis lurus → indikasi ketidaknormalan

#### D. Plot Residual vs Urutan Waktu

Untuk data time series, memeriksa autokorelasi antar residual.

### 2.7.4 Pemeriksaan Asumsi Secara Inferensia (Uji Formal)

#### A. Uji Normalitas

**Uji Kolmogorov-Smirnov:**
- $H_0$: Residual berdistribusi normal
- $H_1$: Residual tidak berdistribusi normal
- Statistik: $D = \max|F_n(x) - F_0(x)|$
- Tolak $H_0$ jika $D > D_{\alpha,n}$

**Uji Shapiro-Wilk (untuk n ≤ 50):**
- $H_0$: Residual berdistribusi normal
- $H_1$: Residual tidak berdistribusi normal
- Statistik: $W = \frac{\left(\sum a_i e_{(i)}\right)^2}{\sum (e_i - \bar{e})^2}$
- Tolak $H_0$ jika $W < W_{\alpha,n}$

**Uji Anderson-Darling:**
- Lebih sensitif di ekor distribusi
- $H_0$: Residual berdistribusi normal
- Statistik: $A^2 = -n - \frac{1}{n}\sum_{i=1}^{n}(2i-1)[\ln F(e_{(i)}) + \ln(1-F(e_{(n+1-i)}))]$

#### B. Uji Homoskedastisitas (Variansi Konstan)

**Uji Breusch-Pagan:**
- $H_0$: $Var(\varepsilon_i) = \sigma^2$ (homoskedastis)
- $H_1$: $Var(\varepsilon_i) \neq \sigma^2$ (heteroskedastis)
- Regresikan $e_i^2$ terhadap $X_1, X_2, ..., X_p$
- Statistik: $BP = \frac{n \cdot R^2_{aux}}{2}$, dimana $R^2_{aux}$ dari regresi auxiliary
- Di bawah $H_0$: $BP \sim \chi^2_p$
- Tolak $H_0$ jika $BP > \chi^2_{\alpha, p}$

**Uji Glejser:**
- Regresikan $|e_i|$ terhadap variabel prediktor
- Jika ada koefisien yang signifikan → heteroskedastis

**Uji Goldfeld-Quandt:**
- Bagi data menjadi dua kelompok berdasarkan salah satu X
- Bandingkan $SSE$ kedua kelompok
- Statistik: $F = \frac{SSE_2 / df_2}{SSE_1 / df_1}$

#### C. Uji Independensi (Autokorelasi)

**Uji Durbin-Watson:**
- $H_0$: Tidak ada autokorelasi orde pertama ($\rho = 0$)
- $H_1$: Ada autokorelasi ($\rho \neq 0$)
- Statistik:

$$d = \frac{\sum_{i=2}^{n}(e_i - e_{i-1})^2}{\sum_{i=1}^{n} e_i^2}$$

- Sifat: $0 \leq d \leq 4$
  - $d \approx 2$: tidak ada autokorelasi
  - $d \approx 0$: autokorelasi positif
  - $d \approx 4$: autokorelasi negatif

- Hubungan dengan koefisien autokorelasi: $d \approx 2(1-\hat{\rho})$

**Aturan keputusan Durbin-Watson:**

| Kondisi | Keputusan |
|---------|-----------|
| $0 < d < d_L$ | Tolak $H_0$ (autokorelasi positif) |
| $d_L \leq d \leq d_U$ | Inconclusive (tidak dapat disimpulkan) |
| $d_U < d < 4-d_U$ | Gagal tolak $H_0$ (tidak ada autokorelasi) |
| $4-d_U \leq d \leq 4-d_L$ | Inconclusive |
| $4-d_L < d < 4$ | Tolak $H_0$ (autokorelasi negatif) |

dimana $d_L$ dan $d_U$ diperoleh dari tabel Durbin-Watson berdasarkan n dan p.

---

## 2.8 RINGKASAN PROSEDUR PENGUJIAN

### Langkah-langkah Lengkap:

```
1. Estimasi Parameter
   β̂ = (X'X)⁻¹X'Y

2. Hitung Tabel ANOVA
   SST = Y'Y - nȲ²
   SSR = β̂'X'Y - nȲ²
   SSE = Y'Y - β̂'X'Y
   MSR = SSR/p
   MSE = SSE/(n-p-1)

3. Uji Serentak (Uji F)
   F = MSR/MSE
   Bandingkan dengan F(α; p, n-p-1)

4. Uji Parsial (Uji t)
   t_j = β̂_j / √(MSE × c_jj)
   Bandingkan dengan t(α/2; n-p-1)

5. Hitung R² dan R²_adj
   R² = SSR/SST
   R²_adj = 1 - (SSE/(n-p-1))/(SST/(n-1))

6. Analisis Residual
   - Plot residual
   - Uji normalitas
   - Uji homoskedastisitas
   - Uji independensi
```

---

## 2.9 CONTOH SOAL LENGKAP

### Data:
Hubungan antara nilai ujian (Y) dengan jam belajar (X₁) dan IQ (X₂):

| i | Y | X₁ | X₂ |
|---|---|----|----|
| 1 | 65 | 3 | 95 |
| 2 | 70 | 4 | 100 |
| 3 | 75 | 5 | 105 |
| 4 | 80 | 6 | 110 |
| 5 | 85 | 7 | 108 |
| 6 | 78 | 5 | 102 |
| 7 | 82 | 6 | 112 |
| 8 | 90 | 8 | 115 |

### Penyelesaian:

**Langkah 1: Bentuk Matriks**

$$\mathbf{X} = \begin{pmatrix} 1&3&95 \\ 1&4&100 \\ 1&5&105 \\ 1&6&110 \\ 1&7&108 \\ 1&5&102 \\ 1&6&112 \\ 1&8&115 \end{pmatrix}, \quad \mathbf{Y} = \begin{pmatrix} 65\\70\\75\\80\\85\\78\\82\\90 \end{pmatrix}$$

**Langkah 2: Hitung X'X, X'Y**

$$\mathbf{X}'\mathbf{X} = \begin{pmatrix} 8 & 44 & 847 \\ 44 & 260 & 4707 \\ 847 & 4707 & 90063 \end{pmatrix}$$

$$\mathbf{X}'\mathbf{Y} = \begin{pmatrix} 625 \\ 3522 \\ 66440 \end{pmatrix}$$

**Langkah 3: Hitung (X'X)⁻¹**

(Menggunakan metode adjoint atau software)

**Langkah 4: Hitung β̂ = (X'X)⁻¹X'Y**

Misalkan diperoleh: $\hat{\beta}_0 = -10.5$, $\hat{\beta}_1 = 3.2$, $\hat{\beta}_2 = 0.55$

Model: $\hat{Y} = -10.5 + 3.2X_1 + 0.55X_2$

**Langkah 5: Tabel ANOVA**

$\bar{Y} = 625/8 = 78.125$

$SST = \mathbf{Y}'\mathbf{Y} - n\bar{Y}^2 = 49025 - 8(78.125)^2 = 49025 - 48828.125 = 196.875$

$SSR = \hat{\boldsymbol{\beta}}'\mathbf{X}'\mathbf{Y} - n\bar{Y}^2$

$SSE = SST - SSR$

| Sumber | df | SS | MS | F |
|--------|----|----|----|----|
| Regresi | 2 | SSR | MSR | MSR/MSE |
| Error | 5 | SSE | MSE | |
| Total | 7 | 196.875 | | |

**Langkah 6: Uji F**

$F_{hitung} = MSR/MSE$

Bandingkan dengan $F_{0.05; 2, 5} = 5.786$

**Langkah 7: Uji t untuk masing-masing parameter**

$t_1 = \hat{\beta}_1 / SE(\hat{\beta}_1)$, bandingkan dengan $t_{0.025; 5} = 2.571$

$t_2 = \hat{\beta}_2 / SE(\hat{\beta}_2)$, bandingkan dengan $t_{0.025; 5} = 2.571$

---

## 2.10 PENANGANAN JIKA ASUMSI DILANGGAR

### 2.10.1 Jika Normalitas Dilanggar

- Transformasi variabel respon (Box-Cox, log, sqrt)
- Gunakan metode robust regression
- Untuk n besar, CLT menjamin kenormalan asimptotik

### 2.10.2 Jika Heteroskedastisitas Terdeteksi

- Transformasi variabel (stabilisasi variansi)
- **Weighted Least Squares (WLS):**
  $$\hat{\boldsymbol{\beta}}_{WLS} = (\mathbf{X}'\mathbf{W}\mathbf{X})^{-1}\mathbf{X}'\mathbf{W}\mathbf{Y}$$
  dimana $\mathbf{W}$ = matriks diagonal bobot
- Gunakan standard error yang robust (White's heteroscedasticity-consistent SE)

### 2.10.3 Jika Autokorelasi Terdeteksi

- Transformasi Cochrane-Orcutt
- Generalized Least Squares (GLS):
  $$\hat{\boldsymbol{\beta}}_{GLS} = (\mathbf{X}'\boldsymbol{\Omega}^{-1}\mathbf{X})^{-1}\mathbf{X}'\boldsymbol{\Omega}^{-1}\mathbf{Y}$$
  dimana $\boldsymbol{\Omega}$ = matriks kovariansi error
- Tambahkan variabel lag

### 2.10.4 Jika Non-Linearitas Terdeteksi

- Transformasi variabel
- Tambahkan variabel kuadratik ($X^2$)
- Gunakan regresi non-linier (Minggu 4)

---

## 2.11 LEVERAGE DAN INFLUENTIAL POINTS

### 2.11.1 Leverage (Titik Pengaruh pada X)

Leverage pengamatan ke-i adalah $h_{ii}$ (elemen diagonal Hat Matrix):

$$h_{ii} = \mathbf{x}_i'(\mathbf{X}'\mathbf{X})^{-1}\mathbf{x}_i$$

**Sifat:**
- $0 \leq h_{ii} \leq 1$
- $\sum_{i=1}^{n} h_{ii} = p + 1$
- Rata-rata leverage = $(p+1)/n$
- Titik berpengaruh tinggi (high leverage): $h_{ii} > 2(p+1)/n$

### 2.11.2 Cook's Distance

Mengukur pengaruh pengamatan ke-i terhadap seluruh vektor $\hat{\boldsymbol{\beta}}$:

$$D_i = \frac{(\hat{\boldsymbol{\beta}} - \hat{\boldsymbol{\beta}}_{(i)})'(\mathbf{X}'\mathbf{X})(\hat{\boldsymbol{\beta}} - \hat{\boldsymbol{\beta}}_{(i)})}{(p+1) \cdot MSE}$$

Formula komputasi:

$$D_i = \frac{r_i^2}{p+1} \cdot \frac{h_{ii}}{1 - h_{ii}}$$

**Kriteria:** Pengamatan influential jika $D_i > F_{0.5; p+1, n-p-1}$ atau sebagai rule of thumb $D_i > 1$.

### 2.11.3 DFFITS

$$DFFITS_i = \frac{\hat{Y}_i - \hat{Y}_{(i)}}{\sqrt{MSE_{(i)} \cdot h_{ii}}} = t_i \sqrt{\frac{h_{ii}}{1-h_{ii}}}$$

**Kriteria:** $|DFFITS_i| > 2\sqrt{(p+1)/n}$

### 2.11.4 DFBETAS

Mengukur pengaruh pengamatan ke-i terhadap estimasi $\hat{\beta}_j$:

$$DFBETAS_{j,i} = \frac{\hat{\beta}_j - \hat{\beta}_{j(i)}}{\sqrt{MSE_{(i)} \cdot c_{jj}}}$$

**Kriteria:** $|DFBETAS_{j,i}| > 2/\sqrt{n}$

---

## 2.12 RINGKASAN RUMUS PENTING

| No | Rumus | Keterangan |
|----|-------|-----------|
| 1 | $F = MSR/MSE$ | Uji serentak |
| 2 | $t_j = \hat{\beta}_j / \sqrt{MSE \cdot c_{jj}}$ | Uji parsial |
| 3 | $d = \sum(e_i - e_{i-1})^2 / \sum e_i^2$ | Durbin-Watson |
| 4 | $r_i = e_i / \sqrt{MSE(1-h_{ii})}$ | Studentized residual |
| 5 | $D_i = \frac{r_i^2}{p+1} \cdot \frac{h_{ii}}{1-h_{ii}}$ | Cook's Distance |
| 6 | $h_{ii} = \mathbf{x}_i'(\mathbf{X}'\mathbf{X})^{-1}\mathbf{x}_i$ | Leverage |

---

## LATIHAN

1. Dari tabel ANOVA berikut, lakukan uji F pada α = 0.05:
   - SSR = 120, SSE = 30, n = 20, p = 3

2. Diketahui $\hat{\beta}_2 = 2.5$ dan $SE(\hat{\beta}_2) = 0.8$, dengan df = 15. Lakukan uji t dua arah pada α = 0.05.

3. Jelaskan perbedaan antara standardized residual, studentized residual, dan studentized deleted residual. Kapan masing-masing digunakan?

4. Dari nilai Durbin-Watson d = 0.85 dengan n = 25 dan p = 2, tentukan kesimpulan uji autokorelasi (gunakan tabel DW: $d_L = 1.206$, $d_U = 1.550$).

5. Buktikan bahwa $Var(\hat{\boldsymbol{\beta}}) = \sigma^2(\mathbf{X}'\mathbf{X})^{-1}$.

---

*Referensi:*
- *Draper, N. dan H. Smith, Applied Regression Analysis, Second Edition, 1998.*
- *Myers, R. H. Classical And Modern Regression With Applications, PWS-Kent Publishing Company, Boston, 1989.*
