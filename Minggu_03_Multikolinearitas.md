# MINGGU 3: MULTIKOLINEARITAS

## Mata Kuliah: Pemodelan Statistika (SD234306)
## Institut Teknologi Sepuluh Nopember

---

## 3.1 PENDAHULUAN

### 3.1.1 Pengertian Multikolinearitas

**Multikolinearitas** adalah kondisi dimana terdapat hubungan linier (korelasi tinggi) antara dua atau lebih variabel prediktor dalam model regresi berganda.

Secara matematis, multikolinearitas terjadi jika terdapat konstanta $c_1, c_2, ..., c_p$ (tidak semuanya nol) sehingga:

$$c_1 X_1 + c_2 X_2 + ... + c_p X_p \approx 0$$

**Multikolinearitas Sempurna (Perfect):** Jika hubungan linier tersebut eksak, maka matriks $\mathbf{X}'\mathbf{X}$ menjadi **singular** (tidak dapat diinverskan) → estimasi OLS tidak mungkin diperoleh.

**Multikolinearitas Mendekati Sempurna (Near):** Hubungan linier tidak eksak tetapi sangat kuat → matriks $\mathbf{X}'\mathbf{X}$ mendekati singular (determinan mendekati nol) → estimasi OLS tidak stabil.

### 3.1.2 Penyebab Multikolinearitas

1. **Sifat data:** Variabel yang secara alamiah berkorelasi (misal: tinggi dan berat badan)
2. **Penggunaan variabel lag:** Dalam data time series
3. **Penggunaan variabel polinomial:** $X, X^2, X^3$ cenderung berkorelasi
4. **Sampel terbatas:** Data yang tidak cukup bervariasi
5. **Over-specification:** Memasukkan terlalu banyak variabel prediktor yang redundan

---

## 3.2 KONSEKUENSI MULTIKOLINEARITAS

### 3.2.1 Dampak pada Estimasi OLS

Ingat bahwa:

$$Var(\hat{\boldsymbol{\beta}}) = \sigma^2 (\mathbf{X}'\mathbf{X})^{-1}$$

Ketika multikolinearitas terjadi:

**1. Variansi estimator membesar:**

$$Var(\hat{\beta}_j) = \sigma^2 \cdot c_{jj} = \frac{\sigma^2}{(1 - R_j^2) \cdot \sum(X_{ij} - \bar{X}_j)^2}$$

dimana $R_j^2$ = koefisien determinasi dari regresi $X_j$ terhadap semua prediktor lainnya.

Jika $R_j^2 \to 1$ (multikolinearitas tinggi), maka $Var(\hat{\beta}_j) \to \infty$.

**2. Interval kepercayaan menjadi sangat lebar:**

$$\hat{\beta}_j \pm t_{\alpha/2} \cdot \underbrace{\sqrt{MSE \cdot c_{jj}}}_{\text{besar}} \implies \text{interval lebar}$$

**3. Estimator menjadi tidak stabil:**
- Perubahan kecil pada data → perubahan besar pada $\hat{\beta}$
- Tanda koefisien bisa berubah (bertentangan dengan logika)

### 3.2.2 Dampak pada Pengujian Hipotesis

**1. Uji t menjadi tidak signifikan:**
- Karena $SE(\hat{\beta}_j)$ besar, maka $t_j = \hat{\beta}_j / SE(\hat{\beta}_j)$ menjadi kecil
- Padahal variabel mungkin sebenarnya penting

**2. Kontradiksi F dan t:**
- Uji F signifikan (model secara keseluruhan bagus)
- Tetapi semua uji t tidak signifikan (seolah tidak ada variabel yang berpengaruh)
- Ini adalah **gejala klasik** multikolinearitas

**3. R² tetap tinggi:**
- Multikolinearitas tidak mempengaruhi kemampuan prediksi model secara keseluruhan
- Tetapi interpretasi individual $\hat{\beta}_j$ tidak reliable

### 3.2.3 Apa yang TIDAK Terpengaruh

- $\hat{\boldsymbol{\beta}}$ tetap BLUE (Gauss-Markov tetap berlaku)
- Kemampuan prediksi (jika struktur korelasi tetap sama di data baru)
- R² dan F-test keseluruhan

---

## 3.3 DETEKSI MULTIKOLINEARITAS

### 3.3.1 Matriks Korelasi Antar Prediktor

Hitung korelasi Pearson antar semua pasangan variabel prediktor:

$$r_{jk} = \frac{\sum_{i=1}^{n}(X_{ij} - \bar{X}_j)(X_{ik} - \bar{X}_k)}{\sqrt{\sum(X_{ij} - \bar{X}_j)^2 \cdot \sum(X_{ik} - \bar{X}_k)^2}}$$

**Indikasi:** Jika $|r_{jk}| > 0.8$ atau $0.9$, terdapat multikolinearitas antara $X_j$ dan $X_k$.

**Keterbatasan:** Hanya mendeteksi kolinearitas **pairwise** (antara dua variabel). Tidak bisa mendeteksi kolinearitas yang melibatkan lebih dari dua variabel sekaligus.

### 3.3.2 Variance Inflation Factor (VIF)

**Definisi:**

$$VIF_j = \frac{1}{1 - R_j^2}, \quad j = 1, 2, ..., p$$

dimana $R_j^2$ = koefisien determinasi dari regresi $X_j$ terhadap semua prediktor lainnya ($X_1, ..., X_{j-1}, X_{j+1}, ..., X_p$).

**Interpretasi:**
- $VIF_j = 1$: Tidak ada korelasi antara $X_j$ dengan prediktor lain
- $VIF_j > 5$: Indikasi multikolinearitas moderat
- $VIF_j > 10$: Multikolinearitas serius (rule of thumb)

**Hubungan VIF dengan Variansi:**

$$Var(\hat{\beta}_j) = \frac{\sigma^2}{\sum(X_{ij} - \bar{X}_j)^2} \cdot VIF_j$$

VIF menunjukkan seberapa besar variansi $\hat{\beta}_j$ membesar akibat multikolinearitas dibandingkan jika $X_j$ tidak berkorelasi dengan prediktor lain.

**Mean VIF:**

$$\overline{VIF} = \frac{1}{p}\sum_{j=1}^{p} VIF_j$$

Jika $\overline{VIF}$ jauh lebih besar dari 1, indikasi multikolinearitas secara umum.

### 3.3.3 Tolerance

**Definisi:**

$$TOL_j = \frac{1}{VIF_j} = 1 - R_j^2$$

**Interpretasi:**
- $TOL_j$ mendekati 1: Tidak ada multikolinearitas
- $TOL_j < 0.1$ (atau 0.2): Indikasi multikolinearitas serius

### 3.3.4 Eigenvalue dan Condition Number

Lakukan dekomposisi eigenvalue dari matriks $\mathbf{X}'\mathbf{X}$ (atau matriks korelasi antar prediktor):

$$\mathbf{X}'\mathbf{X} = \mathbf{P}\boldsymbol{\Lambda}\mathbf{P}'$$

dimana $\lambda_1 \geq \lambda_2 \geq ... \geq \lambda_p > 0$ adalah eigenvalue.

**Condition Number:**

$$\kappa = \sqrt{\frac{\lambda_{max}}{\lambda_{min}}}$$

**Interpretasi:**
| Condition Number | Tingkat Multikolinearitas |
|-----------------|--------------------------|
| $\kappa < 10$ | Tidak ada masalah |
| $10 \leq \kappa < 30$ | Moderat |
| $\kappa \geq 30$ | Serius |

**Condition Index:**

$$CI_k = \sqrt{\frac{\lambda_{max}}{\lambda_k}}, \quad k = 1, 2, ..., p$$

### 3.3.5 Eigenvalue Mendekati Nol

Jika ada eigenvalue $\lambda_k \approx 0$:
- Determinan $|\mathbf{X}'\mathbf{X}| = \prod \lambda_k \approx 0$ → matriks mendekati singular
- Menunjukkan adanya dependensi linier di antara kolom-kolom $\mathbf{X}$

### 3.3.6 Variance Decomposition Proportions

Dekomposisi variansi setiap $\hat{\beta}_j$ berdasarkan eigenvalue:

$$Var(\hat{\beta}_j) = \sigma^2 \sum_{k=1}^{p} \frac{p_{jk}^2}{\lambda_k}$$

dimana $p_{jk}$ = elemen ke-j dari eigenvector ke-k.

**Proportion:**

$$\pi_{jk} = \frac{p_{jk}^2 / \lambda_k}{\sum_{m=1}^{p} p_{jm}^2 / \lambda_m}$$

**Aturan:** Jika suatu eigenvalue kecil ($CI_k$ besar) memiliki proporsi variansi yang tinggi (>0.5) untuk **dua atau lebih** koefisien $\hat{\beta}_j$, maka variabel-variabel tersebut terlibat dalam multikolinearitas.

### 3.3.7 Determinan Matriks Korelasi

$$|\mathbf{R}| = \text{determinan matriks korelasi antar prediktor}$$

- $|\mathbf{R}| = 1$: Tidak ada korelasi sama sekali (orthogonal)
- $|\mathbf{R}| = 0$: Multikolinearitas sempurna
- $|\mathbf{R}|$ mendekati 0: Indikasi multikolinearitas

### 3.3.8 Tabel Ringkasan Metode Deteksi

| Metode | Kriteria Masalah | Kelebihan | Keterbatasan |
|--------|-----------------|-----------|--------------|
| Korelasi Pearson | $|r_{jk}| > 0.8$ | Mudah dihitung | Hanya pairwise |
| VIF | $VIF_j > 10$ | Umum digunakan | Perlu regresi auxiliary |
| Tolerance | $TOL_j < 0.1$ | Sama dengan VIF | Sama dengan VIF |
| Condition Number | $\kappa \geq 30$ | Deteksi multivariate | Interpretasi lebih kompleks |
| Determinan R | Mendekati 0 | Ringkas | Tidak menunjukkan variabel mana |

---

## 3.4 CONTOH PERHITUNGAN VIF

### Data:
Model regresi dengan 3 prediktor: $Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \beta_3 X_3 + \varepsilon$

### Langkah Menghitung VIF:

**Untuk VIF₁:**
1. Regresikan $X_1$ terhadap $X_2$ dan $X_3$:
   $X_1 = \alpha_0 + \alpha_2 X_2 + \alpha_3 X_3 + u$
2. Hitung $R_1^2$ dari regresi ini
3. $VIF_1 = 1/(1 - R_1^2)$

**Untuk VIF₂:**
1. Regresikan $X_2$ terhadap $X_1$ dan $X_3$:
   $X_2 = \alpha_0 + \alpha_1 X_1 + \alpha_3 X_3 + u$
2. Hitung $R_2^2$ dari regresi ini
3. $VIF_2 = 1/(1 - R_2^2)$

**Untuk VIF₃:**
1. Regresikan $X_3$ terhadap $X_1$ dan $X_2$:
   $X_3 = \alpha_0 + \alpha_1 X_1 + \alpha_2 X_2 + u$
2. Hitung $R_3^2$ dari regresi ini
3. $VIF_3 = 1/(1 - R_3^2)$

### Contoh Numerik:

Misalkan:
- $R_1^2 = 0.95$ → $VIF_1 = 1/(1-0.95) = 20$ ⚠️ **Serius**
- $R_2^2 = 0.92$ → $VIF_2 = 1/(1-0.92) = 12.5$ ⚠️ **Serius**
- $R_3^2 = 0.40$ → $VIF_3 = 1/(1-0.40) = 1.67$ ✓ **OK**

**Kesimpulan:** $X_1$ dan $X_2$ saling berkorelasi tinggi (terlibat multikolinearitas).

---

## 3.5 METODE MENGATASI MULTIKOLINEARITAS

### 3.5.1 Menghapus Variabel (Variable Elimination)

**Prinsip:** Hapus salah satu variabel yang terlibat multikolinearitas.

**Kriteria pemilihan variabel yang dihapus:**
- Variabel dengan VIF tertinggi
- Variabel yang secara substantif kurang penting
- Gunakan metode seleksi variabel: Forward, Backward, Stepwise

**Kelebihan:** Sederhana, mudah diinterpretasi
**Kekurangan:** Kehilangan informasi, risiko omitted variable bias

### 3.5.2 Regresi Ridge (Ridge Regression)

**Prinsip:** Menambahkan konstanta positif kecil $k$ (biasing constant) pada diagonal $\mathbf{X}'\mathbf{X}$ untuk menstabilkan invers.

**Estimator Ridge:**

$$\hat{\boldsymbol{\beta}}_{ridge} = (\mathbf{X}'\mathbf{X} + k\mathbf{I})^{-1}\mathbf{X}'\mathbf{Y}$$

dimana:
- $k > 0$ = parameter ridge (biasing parameter)
- $\mathbf{I}$ = matriks identitas berukuran $(p+1) \times (p+1)$

**Sifat Estimator Ridge:**
- **Bias:** $E(\hat{\boldsymbol{\beta}}_{ridge}) \neq \boldsymbol{\beta}$ (bukan estimator tak bias)
- **Variansi lebih kecil:** $Var(\hat{\boldsymbol{\beta}}_{ridge}) < Var(\hat{\boldsymbol{\beta}}_{OLS})$
- **Trade-off bias-variansi:** MSE total bisa lebih kecil meskipun bias

**MSE Estimator:**

$$MSE(\hat{\boldsymbol{\beta}}_{ridge}) = Var(\hat{\boldsymbol{\beta}}_{ridge}) + [Bias(\hat{\boldsymbol{\beta}}_{ridge})]^2$$

Untuk $k$ yang tepat: $MSE(\hat{\boldsymbol{\beta}}_{ridge}) < MSE(\hat{\boldsymbol{\beta}}_{OLS})$

**Pemilihan k:**
- **Ridge Trace:** Plot $\hat{\beta}_j(k)$ vs $k$. Pilih $k$ terkecil yang membuat koefisien stabil.
- **Metode Hoerl-Kennard:** $k = p \cdot MSE / \hat{\boldsymbol{\beta}}_{OLS}'\hat{\boldsymbol{\beta}}_{OLS}$
- **Cross-validation:** Pilih $k$ yang meminimumkan prediction error

**Dalam Notasi Standar (Variabel Terstandarisasi):**

Data distandarisasi sehingga $\mathbf{X}'\mathbf{X}$ menjadi matriks korelasi $\mathbf{R}$:

$$\hat{\boldsymbol{\beta}}^*_{ridge} = (\mathbf{R} + k\mathbf{I})^{-1}\mathbf{R}\hat{\boldsymbol{\beta}}^*_{OLS}$$

### 3.5.3 Regresi LASSO (Least Absolute Shrinkage and Selection Operator)

**Prinsip:** Minimumkan SSE dengan constraint pada jumlah nilai absolut koefisien:

$$\hat{\boldsymbol{\beta}}_{LASSO} = \arg\min_{\boldsymbol{\beta}} \left\{ \sum_{i=1}^{n}(Y_i - \mathbf{x}_i'\boldsymbol{\beta})^2 + \lambda \sum_{j=1}^{p}|\beta_j| \right\}$$

dimana $\lambda > 0$ adalah parameter penalti.

**Kelebihan LASSO:**
- Melakukan shrinkage DAN seleksi variabel (beberapa $\hat{\beta}_j$ bisa menjadi tepat 0)
- Menghasilkan model yang lebih sparse (parsimonious)

### 3.5.4 Principal Component Regression (PCR)

**Prinsip:** Gantikan variabel prediktor asli dengan komponen utama (principal components) yang orthogonal.

**Langkah-langkah:**

1. Standardisasi variabel prediktor
2. Hitung matriks korelasi $\mathbf{R}$ antar prediktor
3. Dekomposisi eigen: $\mathbf{R} = \mathbf{P}\boldsymbol{\Lambda}\mathbf{P}'$
4. Bentuk komponen utama: $\mathbf{Z} = \mathbf{X}^*\mathbf{P}$ dimana $\mathbf{X}^*$ = data terstandarisasi
5. Pilih $m < p$ komponen utama pertama (yang eigenvalue-nya besar)
6. Regresikan Y terhadap $Z_1, Z_2, ..., Z_m$

**Pemilihan m:**
- Pilih komponen yang menjelaskan ≥ 80% total variansi
- Atau hilangkan komponen dengan eigenvalue < 1 (Kaiser criterion)

**Kelebihan:** Menghilangkan multikolinearitas sepenuhnya
**Kekurangan:** Interpretasi kurang intuitif (komponen utama bukan variabel asli)

### 3.5.5 Partial Least Squares (PLS)

**Prinsip:** Mirip PCR, tetapi komponen dibentuk dengan mempertimbangkan hubungan dengan Y (bukan hanya variansi X).

### 3.5.6 Penambahan Data (Augmenting Data)

**Prinsip:** Menambah jumlah pengamatan (n) untuk meningkatkan presisi estimasi.

**Logika:** Meskipun multikolinearitas tetap ada, dengan n lebih besar:
- $\sum(X_{ij} - \bar{X}_j)^2$ membesar
- $Var(\hat{\beta}_j) = \sigma^2 \cdot VIF_j / \sum(X_{ij} - \bar{X}_j)^2$ mengecil

### 3.5.7 Centering (Pemusatan)

**Prinsip:** Gunakan $X_j - \bar{X}_j$ sebagai pengganti $X_j$.

Berguna terutama untuk mengurangi kolinearitas yang disebabkan oleh **variabel polinomial**:
- $X$ dan $X^2$ berkorelasi tinggi
- $(X - \bar{X})$ dan $(X - \bar{X})^2$ berkorelasi jauh lebih rendah

---

## 3.6 PERBANDINGAN METODE PENANGANAN

| Metode | Kapan Digunakan | Kelebihan | Kekurangan |
|--------|----------------|-----------|------------|
| Hapus variabel | Variabel redundan jelas | Sederhana | Omitted variable bias |
| Ridge | Semua variabel diperlukan | Stabil, MSE lebih kecil | Bias, sulit interpretasi k |
| LASSO | Perlu seleksi otomatis | Shrinkage + selection | Bias pada koefisien besar |
| PCR | Banyak variabel berkorelasi | Orthogonal sempurna | Interpretasi sulit |
| Tambah data | Feasible secara praktis | Fundamental | Mahal, kadang tidak mungkin |
| Centering | Multikolinearitas dari polinomial | Mudah | Hanya untuk kasus tertentu |

---

## 3.7 CONTOH SOAL LENGKAP

### Soal:

Diberikan model regresi berganda dengan 3 prediktor dan 10 pengamatan. Matriks korelasi antar prediktor:

$$\mathbf{R} = \begin{pmatrix} 1.00 & 0.92 & 0.35 \\ 0.92 & 1.00 & 0.40 \\ 0.35 & 0.40 & 1.00 \end{pmatrix}$$

Dan diketahui:
- Model OLS: $\hat{Y} = 5.2 + 2.1X_1 - 0.8X_2 + 3.5X_3$
- $MSE = 4.5$
- Elemen diagonal $(X'X)^{-1}$: $c_{11} = 8.2$, $c_{22} = 7.5$, $c_{33} = 1.3$

a) Identifikasi apakah ada multikolinearitas
b) Hitung VIF (jika informasi cukup)
c) Lakukan uji t dan tunjukkan dampak multikolinearitas
d) Sarankan solusi

### Penyelesaian:

**a) Identifikasi:**

Dari matriks korelasi: $r_{12} = 0.92 > 0.8$ → ada indikasi multikolinearitas antara $X_1$ dan $X_2$.

Determinan: $|\mathbf{R}| = 1(1-0.16) - 0.92(0.92-0.14) + 0.35(0.368-0.35)$
$= 0.84 - 0.7176 + 0.0063 = 0.1287$ (mendekati 0, indikasi multikolinearitas)

**b) VIF:**

Untuk menghitung VIF, kita perlu $R_j^2$ dari regresi auxiliary.

Dari matriks korelasi, dengan rumus regresi berganda pada variabel standar:

$R_1^2$ (regresi $X_1$ terhadap $X_2, X_3$):

Menggunakan formula:
$$R_1^2 = \frac{r_{12}^2 + r_{13}^2 - 2r_{12}r_{13}r_{23}}{1 - r_{23}^2}$$
$$= \frac{0.8464 + 0.1225 - 2(0.92)(0.35)(0.40)}{1 - 0.16}$$
$$= \frac{0.8464 + 0.1225 - 0.2576}{0.84} = \frac{0.7113}{0.84} = 0.8468$$

$VIF_1 = 1/(1-0.8468) = 6.53$ ⚠️ (moderat-tinggi)

Dengan cara yang sama, hitung $VIF_2$ dan $VIF_3$.

**c) Uji t:**

$t_1 = 2.1 / \sqrt{4.5 \times 8.2} = 2.1 / \sqrt{36.9} = 2.1 / 6.07 = 0.346$ → Tidak signifikan!

$t_2 = -0.8 / \sqrt{4.5 \times 7.5} = -0.8 / \sqrt{33.75} = -0.8 / 5.81 = -0.138$ → Tidak signifikan!

$t_3 = 3.5 / \sqrt{4.5 \times 1.3} = 3.5 / \sqrt{5.85} = 3.5 / 2.42 = 1.447$ → Tidak signifikan!

Perhatikan: $X_1$ memiliki $\hat{\beta}_1 = 2.1$ yang tampak besar, tetapi $SE$ sangat besar karena $c_{11} = 8.2$ (akibat multikolinearitas), sehingga uji t tidak signifikan.

**d) Saran Solusi:**
1. Karena $X_1$ dan $X_2$ sangat berkorelasi ($r = 0.92$), pertimbangkan menghapus salah satu
2. Atau gunakan Ridge Regression dengan $k$ yang dipilih via Ridge Trace
3. Atau lakukan PCR: gabungkan $X_1$ dan $X_2$ menjadi satu komponen utama

---

## 3.8 RIDGE REGRESSION: CONTOH NUMERIK

### Data (Variabel Terstandarisasi):

Matriks korelasi prediktor:
$$\mathbf{R} = \begin{pmatrix} 1.0 & 0.9 \\ 0.9 & 1.0 \end{pmatrix}$$

Korelasi prediktor-respon: $r_{Y1} = 0.8$, $r_{Y2} = 0.7$

### OLS pada Data Standar:

$$\hat{\boldsymbol{\beta}}^* = \mathbf{R}^{-1}\mathbf{r} = \begin{pmatrix} 1.0 & 0.9 \\ 0.9 & 1.0 \end{pmatrix}^{-1} \begin{pmatrix} 0.8 \\ 0.7 \end{pmatrix}$$

Invers:
$$\mathbf{R}^{-1} = \frac{1}{1-0.81}\begin{pmatrix} 1.0 & -0.9 \\ -0.9 & 1.0 \end{pmatrix} = \frac{1}{0.19}\begin{pmatrix} 1.0 & -0.9 \\ -0.9 & 1.0 \end{pmatrix} = \begin{pmatrix} 5.26 & -4.74 \\ -4.74 & 5.26 \end{pmatrix}$$

$$\hat{\boldsymbol{\beta}}^* = \begin{pmatrix} 5.26(0.8) - 4.74(0.7) \\ -4.74(0.8) + 5.26(0.7) \end{pmatrix} = \begin{pmatrix} 4.208 - 3.318 \\ -3.792 + 3.682 \end{pmatrix} = \begin{pmatrix} 0.89 \\ -0.11 \end{pmatrix}$$

**Masalah:** $\hat{\beta}_2^* = -0.11$ bertanda negatif padahal korelasi $r_{Y2} = 0.7$ positif! Ini akibat multikolinearitas.

### Ridge dengan k = 0.1:

$$\hat{\boldsymbol{\beta}}^*_{ridge} = (\mathbf{R} + 0.1\mathbf{I})^{-1}\mathbf{r} = \begin{pmatrix} 1.1 & 0.9 \\ 0.9 & 1.1 \end{pmatrix}^{-1} \begin{pmatrix} 0.8 \\ 0.7 \end{pmatrix}$$

$$= \frac{1}{1.21-0.81}\begin{pmatrix} 1.1 & -0.9 \\ -0.9 & 1.1 \end{pmatrix}\begin{pmatrix} 0.8 \\ 0.7 \end{pmatrix} = \frac{1}{0.40}\begin{pmatrix} 0.88-0.63 \\ -0.72+0.77 \end{pmatrix}$$

$$= 2.5\begin{pmatrix} 0.25 \\ 0.05 \end{pmatrix} = \begin{pmatrix} 0.625 \\ 0.125 \end{pmatrix}$$

**Hasil:** Sekarang $\hat{\beta}_2^* = 0.125 > 0$ (tanda sudah sesuai dengan korelasi positif!). Koefisien lebih stabil dan masuk akal.

### Ridge dengan k = 0.3:

$$\hat{\boldsymbol{\beta}}^*_{ridge} = \begin{pmatrix} 1.3 & 0.9 \\ 0.9 & 1.3 \end{pmatrix}^{-1}\begin{pmatrix} 0.8 \\ 0.7 \end{pmatrix} = \frac{1}{1.69-0.81}\begin{pmatrix} 1.3 & -0.9 \\ -0.9 & 1.3 \end{pmatrix}\begin{pmatrix} 0.8 \\ 0.7 \end{pmatrix}$$

$$= \frac{1}{0.88}\begin{pmatrix} 1.04-0.63 \\ -0.72+0.91 \end{pmatrix} = \frac{1}{0.88}\begin{pmatrix} 0.41 \\ 0.19 \end{pmatrix} = \begin{pmatrix} 0.466 \\ 0.216 \end{pmatrix}$$

### Ridge Trace:

| k | $\hat{\beta}_1^*$ | $\hat{\beta}_2^*$ |
|---|---|---|
| 0 (OLS) | 0.89 | -0.11 |
| 0.05 | 0.74 | 0.02 |
| 0.10 | 0.625 | 0.125 |
| 0.20 | 0.53 | 0.18 |
| 0.30 | 0.47 | 0.22 |
| 0.50 | 0.38 | 0.25 |
| 1.00 | 0.28 | 0.25 |

Pilih k = 0.1 atau 0.2 (koefisien mulai stabil, tanda sudah konsisten).

---

## 3.9 PRINCIPAL COMPONENT REGRESSION: CONTOH

### Langkah-langkah:

**1. Eigenvalue decomposition dari R:**

$$\mathbf{R} = \begin{pmatrix} 1.0 & 0.9 \\ 0.9 & 1.0 \end{pmatrix}$$

Eigenvalues:
$$|\mathbf{R} - \lambda\mathbf{I}| = 0$$
$$(1-\lambda)^2 - 0.81 = 0$$
$$\lambda^2 - 2\lambda + 0.19 = 0$$
$$\lambda_1 = 1.9, \quad \lambda_2 = 0.1$$

Condition Number: $\kappa = \sqrt{1.9/0.1} = \sqrt{19} = 4.36$ (tidak terlalu serius dalam kasus 2 variabel)

**2. Eigenvectors:**

Untuk $\lambda_1 = 1.9$: $\mathbf{v}_1 = \frac{1}{\sqrt{2}}(1, 1)'$

Untuk $\lambda_2 = 0.1$: $\mathbf{v}_2 = \frac{1}{\sqrt{2}}(1, -1)'$

**3. Komponen Utama:**

$$Z_1 = \frac{1}{\sqrt{2}}(X_1^* + X_2^*) \quad \text{(komponen "rata-rata")}$$

$$Z_2 = \frac{1}{\sqrt{2}}(X_1^* - X_2^*) \quad \text{(komponen "perbedaan")}$$

**4. Regresi pada Komponen:**

Karena $\lambda_2 = 0.1$ sangat kecil, hapus $Z_2$ dan regresikan Y hanya terhadap $Z_1$.

---

## 3.10 RINGKASAN RUMUS PENTING

| No | Rumus | Keterangan |
|----|-------|-----------|
| 1 | $VIF_j = 1/(1-R_j^2)$ | Variance Inflation Factor |
| 2 | $TOL_j = 1 - R_j^2 = 1/VIF_j$ | Tolerance |
| 3 | $\kappa = \sqrt{\lambda_{max}/\lambda_{min}}$ | Condition Number |
| 4 | $\hat{\boldsymbol{\beta}}_{ridge} = (\mathbf{X}'\mathbf{X} + k\mathbf{I})^{-1}\mathbf{X}'\mathbf{Y}$ | Ridge Estimator |
| 5 | $Var(\hat{\beta}_j) = \sigma^2 \cdot VIF_j / \sum(X_{ij}-\bar{X}_j)^2$ | Variansi dengan VIF |

---

## LATIHAN

1. Jelaskan mengapa multikolinearitas menyebabkan kontradiksi antara uji F (signifikan) dan uji t (tidak signifikan).

2. Diberikan matriks korelasi:
$$\mathbf{R} = \begin{pmatrix} 1.0 & 0.85 & 0.30 \\ 0.85 & 1.0 & 0.25 \\ 0.30 & 0.25 & 1.0 \end{pmatrix}$$
   Hitung VIF untuk $X_1$, $X_2$, dan $X_3$.

3. Dari soal no. 2, hitung eigenvalue dan condition number. Apakah mengindikasikan multikolinearitas?

4. Lakukan Ridge Regression pada soal no. 2 dengan $k = 0.05, 0.1, 0.2$ dan gambarkan Ridge Trace.

5. Jelaskan perbedaan antara Ridge Regression dan LASSO. Kapan masing-masing lebih sesuai?

6. Mengapa centering ($X - \bar{X}$) membantu mengurangi multikolinearitas pada model polinomial?

---

*Referensi:*
- *Draper, N. dan H. Smith, Applied Regression Analysis, Second Edition, 1998.*
- *Myers, R. H. Classical And Modern Regression With Applications, PWS-Kent Publishing Company, Boston, 1989.*
- *Montgomery, D.C. dan Peck, E.A. (1982) Introduction to Linear Regression Analysis, John Wiley and Sons Inc, New York.*
