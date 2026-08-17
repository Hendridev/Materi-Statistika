# MINGGU 1: ANALISIS REGRESI LINIER SEDERHANA DAN BERGANDA

## Mata Kuliah: Pemodelan Statistika (SD234306)
## Institut Teknologi Sepuluh Nopember

---

## 1.1 PENDAHULUAN

### 1.1.1 Perbedaan Analisis Regresi dan Korelasi

**Analisis Korelasi** mengukur kekuatan dan arah hubungan linier antara dua variabel (X dan Y) tanpa membedakan mana yang dependen/independen. Ukurannya adalah koefisien korelasi Pearson:

$$r = \frac{\sum_{i=1}^{n}(x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum_{i=1}^{n}(x_i - \bar{x})^2 \cdot \sum_{i=1}^{n}(y_i - \bar{y})^2}}$$

Sifat: $-1 \leq r \leq 1$

**Analisis Regresi** memodelkan hubungan fungsional antara variabel dependen (respon, Y) dengan satu atau lebih variabel independen (prediktor, X). Tujuannya:
- Menaksir nilai Y berdasarkan nilai X
- Mengukur pengaruh X terhadap Y
- Meramalkan (prediksi) nilai Y

**Perbedaan Kunci:**
| Aspek | Korelasi | Regresi |
|-------|----------|---------|
| Tujuan | Mengukur keeratan hubungan | Memodelkan hubungan fungsional |
| Arah | Simetris (X↔Y) | Asimetris (X→Y) |
| Output | Koefisien r | Persamaan model Y = f(X) |
| Peran variabel | Setara | Dibedakan (dependen vs independen) |

---

## 1.2 MODEL REGRESI LINIER SEDERHANA (Simple Linear Regression)

### 1.2.1 Definisi Model

Model regresi linier sederhana menghubungkan satu variabel respon Y dengan satu variabel prediktor X:

$$Y_i = \beta_0 + \beta_1 X_i + \varepsilon_i, \quad i = 1, 2, ..., n$$

Dimana:
- $Y_i$ = nilai variabel respon pengamatan ke-i
- $X_i$ = nilai variabel prediktor pengamatan ke-i
- $\beta_0$ = parameter intercept (konstanta)
- $\beta_1$ = parameter slope (koefisien regresi)
- $\varepsilon_i$ = error/galat pengamatan ke-i
- $n$ = banyaknya pengamatan

### 1.2.2 Asumsi Model

1. **Linearitas**: Hubungan antara X dan Y bersifat linier
2. **Independensi**: $\varepsilon_i$ saling independen satu sama lain
3. **Homoskedastisitas**: $Var(\varepsilon_i) = \sigma^2$ (konstan untuk semua i)
4. **Normalitas**: $\varepsilon_i \sim N(0, \sigma^2)$

### 1.2.3 Estimasi Parameter dengan Metode OLS (Ordinary Least Squares)

**Prinsip OLS**: Meminimumkan jumlah kuadrat error (Sum of Squared Errors):

$$SSE = \sum_{i=1}^{n} \varepsilon_i^2 = \sum_{i=1}^{n}(Y_i - \beta_0 - \beta_1 X_i)^2$$

**Turunan parsial dan penyelesaian:**

$$\frac{\partial SSE}{\partial \beta_0} = -2\sum_{i=1}^{n}(Y_i - \beta_0 - \beta_1 X_i) = 0$$

$$\frac{\partial SSE}{\partial \beta_1} = -2\sum_{i=1}^{n}X_i(Y_i - \beta_0 - \beta_1 X_i) = 0$$

**Persamaan Normal (Normal Equations):**

$$n\hat{\beta}_0 + \hat{\beta}_1 \sum X_i = \sum Y_i \quad ...(1)$$

$$\hat{\beta}_0 \sum X_i + \hat{\beta}_1 \sum X_i^2 = \sum X_i Y_i \quad ...(2)$$

**Solusi:**

$$\hat{\beta}_1 = \frac{n\sum X_i Y_i - \sum X_i \sum Y_i}{n\sum X_i^2 - (\sum X_i)^2} = \frac{S_{xy}}{S_{xx}}$$

$$\hat{\beta}_0 = \bar{Y} - \hat{\beta}_1 \bar{X}$$

Dimana:
- $S_{xy} = \sum_{i=1}^{n}(X_i - \bar{X})(Y_i - \bar{Y}) = \sum X_i Y_i - n\bar{X}\bar{Y}$
- $S_{xx} = \sum_{i=1}^{n}(X_i - \bar{X})^2 = \sum X_i^2 - n\bar{X}^2$

### 1.2.4 Interpretasi Parameter

- $\hat{\beta}_0$: Nilai prediksi Y ketika X = 0 (intercept)
- $\hat{\beta}_1$: Perubahan rata-rata Y untuk setiap kenaikan 1 unit X (slope)

---

## 1.3 MODEL REGRESI LINIER BERGANDA (Multiple Linear Regression)

### 1.3.1 Definisi Model

Model regresi linier berganda menghubungkan Y dengan p variabel prediktor:

$$Y_i = \beta_0 + \beta_1 X_{i1} + \beta_2 X_{i2} + ... + \beta_p X_{ip} + \varepsilon_i$$

Untuk i = 1, 2, ..., n (n pengamatan) dan p variabel prediktor.

### 1.3.2 Terminologi

| Istilah | Keterangan |
|---------|-----------|
| Variabel Respon (Y) | Variabel yang nilainya ingin diprediksi/dijelaskan |
| Variabel Prediktor (X) | Variabel yang digunakan untuk memprediksi Y |
| Parameter ($\beta$) | Koefisien yang menunjukkan pengaruh masing-masing X |
| Error ($\varepsilon$) | Selisih antara nilai aktual dan prediksi |

### 1.3.3 Jenis Variabel dan Data

**Jenis Variabel:**
- Variabel Kontinyu: nilai numerik (tinggi, berat, suhu)
- Variabel Diskrit: nilai cacahan (jumlah anak, jumlah kerusakan)
- Variabel Kategori: level/kelas (jenis kelamin, wilayah) → perlu dummy

**Jenis Data:**
- Data Cross-section: pengamatan pada satu waktu
- Data Time Series: pengamatan sepanjang waktu
- Data Panel: kombinasi cross-section dan time series

### 1.3.4 Struktur Data

| Obs | Y | X₁ | X₂ | ... | Xₚ |
|-----|---|----|----|-----|-----|
| 1 | Y₁ | X₁₁ | X₁₂ | ... | X₁ₚ |
| 2 | Y₂ | X₂₁ | X₂₂ | ... | X₂ₚ |
| ⋮ | ⋮ | ⋮ | ⋮ | ⋱ | ⋮ |
| n | Yₙ | Xₙ₁ | Xₙ₂ | ... | Xₙₚ |

---

## 1.4 PENDEKATAN MATRIKS (Matrix Approach)

### 1.4.1 Notasi Matriks

Model regresi dalam bentuk matriks:

$$\mathbf{Y} = \mathbf{X}\boldsymbol{\beta} + \boldsymbol{\varepsilon}$$

Dimana:

$$\mathbf{Y}_{n \times 1} = \begin{pmatrix} Y_1 \\ Y_2 \\ \vdots \\ Y_n \end{pmatrix}, \quad \mathbf{X}_{n \times (p+1)} = \begin{pmatrix} 1 & X_{11} & X_{12} & \cdots & X_{1p} \\ 1 & X_{21} & X_{22} & \cdots & X_{2p} \\ \vdots & \vdots & \vdots & \ddots & \vdots \\ 1 & X_{n1} & X_{n2} & \cdots & X_{np} \end{pmatrix}$$

$$\boldsymbol{\beta}_{(p+1) \times 1} = \begin{pmatrix} \beta_0 \\ \beta_1 \\ \vdots \\ \beta_p \end{pmatrix}, \quad \boldsymbol{\varepsilon}_{n \times 1} = \begin{pmatrix} \varepsilon_1 \\ \varepsilon_2 \\ \vdots \\ \varepsilon_n \end{pmatrix}$$

### 1.4.2 Asumsi dalam Notasi Matriks

- $E(\boldsymbol{\varepsilon}) = \mathbf{0}$ (vektor nol)
- $Var(\boldsymbol{\varepsilon}) = \sigma^2 \mathbf{I}_n$ (matriks kovarians)

dimana $\mathbf{I}_n$ adalah matriks identitas berukuran $n \times n$.

### 1.4.3 Estimasi Parameter OLS dengan Matriks

**Fungsi yang diminimumkan:**

$$SSE = \boldsymbol{\varepsilon}'\boldsymbol{\varepsilon} = (\mathbf{Y} - \mathbf{X}\boldsymbol{\beta})'(\mathbf{Y} - \mathbf{X}\boldsymbol{\beta})$$

**Ekspansi:**

$$SSE = \mathbf{Y}'\mathbf{Y} - 2\boldsymbol{\beta}'\mathbf{X}'\mathbf{Y} + \boldsymbol{\beta}'\mathbf{X}'\mathbf{X}\boldsymbol{\beta}$$

**Turunan terhadap β dan disamakan nol:**

$$\frac{\partial SSE}{\partial \boldsymbol{\beta}} = -2\mathbf{X}'\mathbf{Y} + 2\mathbf{X}'\mathbf{X}\boldsymbol{\beta} = \mathbf{0}$$

**Persamaan Normal dalam Matriks:**

$$\mathbf{X}'\mathbf{X}\hat{\boldsymbol{\beta}} = \mathbf{X}'\mathbf{Y}$$

**Solusi (jika X'X invertible):**

$$\boxed{\hat{\boldsymbol{\beta}} = (\mathbf{X}'\mathbf{X})^{-1}\mathbf{X}'\mathbf{Y}}$$

### 1.4.4 Langkah Perhitungan Matriks

**Langkah 1:** Bentuk matriks X (tambahkan kolom 1 di depan) dan vektor Y

**Langkah 2:** Hitung $\mathbf{X}'\mathbf{X}$ (matriks simetris berukuran $(p+1) \times (p+1)$)

**Langkah 3:** Hitung $\mathbf{X}'\mathbf{Y}$ (vektor berukuran $(p+1) \times 1$)

**Langkah 4:** Hitung $(\mathbf{X}'\mathbf{X})^{-1}$ (invers matriks)

**Langkah 5:** Hitung $\hat{\boldsymbol{\beta}} = (\mathbf{X}'\mathbf{X})^{-1}\mathbf{X}'\mathbf{Y}$

### 1.4.5 Contoh Perhitungan (2 Prediktor)

Misalkan model: $Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \varepsilon$

Dengan data 5 pengamatan:

| i | Y | X₁ | X₂ |
|---|---|----|----|
| 1 | 10 | 2 | 1 |
| 2 | 15 | 3 | 2 |
| 3 | 18 | 4 | 3 |
| 4 | 22 | 5 | 2 |
| 5 | 25 | 6 | 4 |

**Matriks:**

$$\mathbf{X} = \begin{pmatrix} 1 & 2 & 1 \\ 1 & 3 & 2 \\ 1 & 4 & 3 \\ 1 & 5 & 2 \\ 1 & 6 & 4 \end{pmatrix}, \quad \mathbf{Y} = \begin{pmatrix} 10 \\ 15 \\ 18 \\ 22 \\ 25 \end{pmatrix}$$

**Hitung X'X:**

$$\mathbf{X}'\mathbf{X} = \begin{pmatrix} 1&1&1&1&1 \\ 2&3&4&5&6 \\ 1&2&3&2&4 \end{pmatrix} \begin{pmatrix} 1&2&1 \\ 1&3&2 \\ 1&4&3 \\ 1&5&2 \\ 1&6&4 \end{pmatrix} = \begin{pmatrix} 5 & 20 & 12 \\ 20 & 90 & 52 \\ 12 & 52 & 34 \end{pmatrix}$$

**Hitung X'Y:**

$$\mathbf{X}'\mathbf{Y} = \begin{pmatrix} 1&1&1&1&1 \\ 2&3&4&5&6 \\ 1&2&3&2&4 \end{pmatrix} \begin{pmatrix} 10\\15\\18\\22\\25 \end{pmatrix} = \begin{pmatrix} 90 \\ 393 \\ 227 \end{pmatrix}$$

**Hitung (X'X)⁻¹ kemudian β̂ = (X'X)⁻¹X'Y**

(Proses invers matriks 3×3 menggunakan metode adjoint atau eliminasi Gauss-Jordan)

---

## 1.5 SIFAT-SIFAT ESTIMATOR OLS

### 1.5.1 Teorema Gauss-Markov

Jika asumsi model terpenuhi, maka estimator OLS bersifat **BLUE** (Best Linear Unbiased Estimator):

1. **Linear**: $\hat{\boldsymbol{\beta}}$ merupakan fungsi linier dari Y
2. **Unbiased** (Tak Bias): $E(\hat{\boldsymbol{\beta}}) = \boldsymbol{\beta}$
3. **Best** (Terbaik): Memiliki variansi minimum di antara semua estimator linier tak bias

### 1.5.2 Variansi Estimator

$$Var(\hat{\boldsymbol{\beta}}) = \sigma^2 (\mathbf{X}'\mathbf{X})^{-1}$$

Estimator tak bias untuk $\sigma^2$:

$$\hat{\sigma}^2 = MSE = \frac{SSE}{n - p - 1}$$

dimana:
- $SSE = \mathbf{Y}'\mathbf{Y} - \hat{\boldsymbol{\beta}}'\mathbf{X}'\mathbf{Y}$
- $n - p - 1$ = derajat bebas error

---

## 1.6 PREDIKSI RESPON

### 1.6.1 Prediksi Titik (Point Prediction)

Nilai prediksi (fitted value) untuk pengamatan ke-i:

$$\hat{Y}_i = \hat{\beta}_0 + \hat{\beta}_1 X_{i1} + \hat{\beta}_2 X_{i2} + ... + \hat{\beta}_p X_{ip}$$

Dalam notasi matriks:

$$\hat{\mathbf{Y}} = \mathbf{X}\hat{\boldsymbol{\beta}} = \mathbf{X}(\mathbf{X}'\mathbf{X})^{-1}\mathbf{X}'\mathbf{Y} = \mathbf{H}\mathbf{Y}$$

dimana $\mathbf{H} = \mathbf{X}(\mathbf{X}'\mathbf{X})^{-1}\mathbf{X}'$ disebut **Hat Matrix** (matriks topi).

**Sifat Hat Matrix:**
- $\mathbf{H}$ simetris: $\mathbf{H}' = \mathbf{H}$
- $\mathbf{H}$ idempoten: $\mathbf{H}\mathbf{H} = \mathbf{H}$
- $trace(\mathbf{H}) = p + 1$

### 1.6.2 Prediksi untuk Nilai Baru X₀

Untuk titik baru $\mathbf{x}_0 = (1, x_{01}, x_{02}, ..., x_{0p})'$:

$$\hat{Y}_0 = \mathbf{x}_0'\hat{\boldsymbol{\beta}}$$

### 1.6.3 Interval Kepercayaan untuk Rata-rata Respon

Interval kepercayaan $(1-\alpha)100\%$ untuk $E(Y|X=x_0)$:

$$\hat{Y}_0 \pm t_{\alpha/2, n-p-1} \cdot \sqrt{MSE \cdot \mathbf{x}_0'(\mathbf{X}'\mathbf{X})^{-1}\mathbf{x}_0}$$

### 1.6.4 Interval Prediksi untuk Observasi Individual

Interval prediksi $(1-\alpha)100\%$ untuk observasi baru:

$$\hat{Y}_0 \pm t_{\alpha/2, n-p-1} \cdot \sqrt{MSE \cdot (1 + \mathbf{x}_0'(\mathbf{X}'\mathbf{X})^{-1}\mathbf{x}_0)}$$

**Catatan:** Interval prediksi selalu lebih lebar dari interval kepercayaan karena ada tambahan ketidakpastian dari variabilitas individual.

---

## 1.7 KOEFISIEN DETERMINASI (R²)

### 1.7.1 Dekomposisi Total Variasi

$$SST = SSR + SSE$$

Dimana:
- $SST = \sum(Y_i - \bar{Y})^2 = \mathbf{Y}'\mathbf{Y} - n\bar{Y}^2$ (Total Sum of Squares)
- $SSR = \sum(\hat{Y}_i - \bar{Y})^2 = \hat{\boldsymbol{\beta}}'\mathbf{X}'\mathbf{Y} - n\bar{Y}^2$ (Regression Sum of Squares)
- $SSE = \sum(Y_i - \hat{Y}_i)^2 = \mathbf{Y}'\mathbf{Y} - \hat{\boldsymbol{\beta}}'\mathbf{X}'\mathbf{Y}$ (Error Sum of Squares)

### 1.7.2 Koefisien Determinasi

$$R^2 = \frac{SSR}{SST} = 1 - \frac{SSE}{SST}$$

**Interpretasi:** Proporsi variasi Y yang dijelaskan oleh model regresi. Nilai $0 \leq R^2 \leq 1$.

### 1.7.3 R² Adjusted

Untuk mengatasi masalah R² yang selalu naik ketika variabel ditambahkan:

$$R^2_{adj} = 1 - \frac{SSE/(n-p-1)}{SST/(n-1)} = 1 - \frac{n-1}{n-p-1}(1 - R^2)$$

---

## 1.8 RESIDUAL

### 1.8.1 Definisi Residual

$$e_i = Y_i - \hat{Y}_i$$

Dalam matriks:

$$\mathbf{e} = \mathbf{Y} - \hat{\mathbf{Y}} = (\mathbf{I} - \mathbf{H})\mathbf{Y}$$

### 1.8.2 Sifat Residual

1. $\sum_{i=1}^{n} e_i = 0$
2. $\sum_{i=1}^{n} X_{ij} e_i = 0$ untuk semua j
3. $\sum_{i=1}^{n} \hat{Y}_i e_i = 0$
4. $Var(\mathbf{e}) = \sigma^2(\mathbf{I} - \mathbf{H})$

---

## 1.9 CONTOH SOAL LENGKAP

### Soal:
Diberikan data berikut tentang hubungan antara pengeluaran iklan (X₁, dalam juta), jumlah karyawan (X₂), dan penjualan (Y, dalam miliar):

| i | Y | X₁ | X₂ |
|---|---|----|----|
| 1 | 5 | 1 | 3 |
| 2 | 8 | 2 | 5 |
| 3 | 9 | 3 | 4 |
| 4 | 12 | 4 | 7 |
| 5 | 14 | 5 | 6 |
| 6 | 16 | 6 | 8 |

Tentukan:
a) Model regresi linier berganda dengan pendekatan matriks
b) Prediksi Y jika X₁ = 3.5 dan X₂ = 5

### Penyelesaian:

**a) Estimasi Parameter:**

$$\mathbf{X} = \begin{pmatrix} 1&1&3 \\ 1&2&5 \\ 1&3&4 \\ 1&4&7 \\ 1&5&6 \\ 1&6&8 \end{pmatrix}, \quad \mathbf{Y} = \begin{pmatrix} 5\\8\\9\\12\\14\\16 \end{pmatrix}$$

**X'X:**

$$\mathbf{X}'\mathbf{X} = \begin{pmatrix} 6 & 21 & 33 \\ 21 & 91 & 125 \\ 33 & 125 & 199 \end{pmatrix}$$

**X'Y:**

$$\mathbf{X}'\mathbf{Y} = \begin{pmatrix} 64 \\ 263 \\ 383 \end{pmatrix}$$

Setelah menghitung $(X'X)^{-1}$ dan mengalikan dengan $X'Y$, diperoleh $\hat{\boldsymbol{\beta}}$.

**b) Prediksi:**

$$\hat{Y}_0 = \hat{\beta}_0 + \hat{\beta}_1(3.5) + \hat{\beta}_2(5)$$

---

## 1.10 RINGKASAN RUMUS PENTING

| No | Rumus | Keterangan |
|----|-------|-----------|
| 1 | $\hat{\boldsymbol{\beta}} = (\mathbf{X}'\mathbf{X})^{-1}\mathbf{X}'\mathbf{Y}$ | Estimator OLS |
| 2 | $\hat{\mathbf{Y}} = \mathbf{X}\hat{\boldsymbol{\beta}}$ | Nilai prediksi |
| 3 | $\mathbf{e} = \mathbf{Y} - \hat{\mathbf{Y}}$ | Residual |
| 4 | $SSE = \mathbf{Y}'\mathbf{Y} - \hat{\boldsymbol{\beta}}'\mathbf{X}'\mathbf{Y}$ | Sum of Squares Error |
| 5 | $MSE = SSE/(n-p-1)$ | Mean Square Error |
| 6 | $Var(\hat{\boldsymbol{\beta}}) = \sigma^2(\mathbf{X}'\mathbf{X})^{-1}$ | Variansi estimator |
| 7 | $R^2 = 1 - SSE/SST$ | Koefisien determinasi |

---

## LATIHAN

1. Buktikan bahwa $E(\hat{\boldsymbol{\beta}}) = \boldsymbol{\beta}$ (sifat tak bias).
2. Buktikan bahwa $SST = SSR + SSE$ menggunakan pendekatan matriks.
3. Diberikan data, hitung $\hat{\boldsymbol{\beta}}$ dengan pendekatan matriks dan interpretasikan hasilnya.
4. Hitung interval kepercayaan 95% untuk $E(Y|X_0)$ pada contoh soal di atas.

---

*Referensi: Draper, N. dan H. Smith, Applied Regression Analysis, Second Edition, 1998.*
