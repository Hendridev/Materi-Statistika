# MINGGU 4: REGRESI VARIABEL DUMMY DAN REGRESI NONLINIER

## Mata Kuliah: Pemodelan Statistika (SD234306)
## Institut Teknologi Sepuluh Nopember

---

# BAGIAN A: REGRESI VARIABEL DUMMY

## 4.1 PENDAHULUAN VARIABEL DUMMY

### 4.1.1 Pengertian Variabel Dummy

**Variabel Dummy** (variabel indikator/binary) adalah variabel buatan yang bernilai 0 atau 1, digunakan untuk memasukkan informasi kualitatif (kategorikal) ke dalam model regresi.

Contoh variabel kualitatif:
- Jenis kelamin (Laki-laki / Perempuan)
- Status pernikahan (Menikah / Belum)
- Wilayah (Kota A / Kota B / Kota C)
- Musim (Kemarau / Hujan)

### 4.1.2 Aturan Pembentukan Variabel Dummy

> **Aturan:** Jika variabel kualitatif memiliki **k kategori**, maka diperlukan **(k-1) variabel dummy**.

Alasan: Jika menggunakan k dummy, maka akan terjadi **multikolinearitas sempurna** (dummy trap) karena penjumlahan semua dummy = 1 (sama dengan kolom intercept).

### 4.1.3 Contoh Pembentukan

**Variabel dengan 2 kategori (Jenis Kelamin):**

$$D_1 = \begin{cases} 1 & \text{jika Laki-laki} \\ 0 & \text{jika Perempuan (referensi)} \end{cases}$$

**Variabel dengan 3 kategori (Wilayah: A, B, C):**

$$D_1 = \begin{cases} 1 & \text{jika Wilayah B} \\ 0 & \text{lainnya} \end{cases}, \quad D_2 = \begin{cases} 1 & \text{jika Wilayah C} \\ 0 & \text{lainnya} \end{cases}$$

Wilayah A menjadi **kategori referensi** (reference/baseline category).

**Variabel dengan 4 kategori (Musim: Q1, Q2, Q3, Q4):**

$$D_1 = \begin{cases} 1 & \text{jika Q2} \\ 0 & \text{lainnya} \end{cases}, \quad D_2 = \begin{cases} 1 & \text{jika Q3} \\ 0 & \text{lainnya} \end{cases}, \quad D_3 = \begin{cases} 1 & \text{jika Q4} \\ 0 & \text{lainnya} \end{cases}$$

---

## 4.2 MODEL REGRESI DENGAN VARIABEL DUMMY

### 4.2.1 Model Hanya dengan Dummy (ANOVA Model)

**Satu variabel kualitatif (2 kategori):**

$$Y_i = \beta_0 + \beta_1 D_{1i} + \varepsilon_i$$

Interpretasi:
- Jika $D_1 = 0$ (Perempuan): $E(Y) = \beta_0$ → rata-rata Y untuk kategori referensi
- Jika $D_1 = 1$ (Laki-laki): $E(Y) = \beta_0 + \beta_1$ → rata-rata Y untuk kategori 1

$\beta_1$ = **perbedaan rata-rata** antara Laki-laki dan Perempuan (efek diferensial)

**Satu variabel kualitatif (3 kategori):**

$$Y_i = \beta_0 + \beta_1 D_{1i} + \beta_2 D_{2i} + \varepsilon_i$$

Interpretasi:
- Wilayah A ($D_1=0, D_2=0$): $E(Y) = \beta_0$
- Wilayah B ($D_1=1, D_2=0$): $E(Y) = \beta_0 + \beta_1$
- Wilayah C ($D_1=0, D_2=1$): $E(Y) = \beta_0 + \beta_2$

### 4.2.2 Model Campuran: Dummy + Variabel Kontinu (ANCOVA Model)

$$Y_i = \beta_0 + \beta_1 X_i + \beta_2 D_i + \varepsilon_i$$

dimana:
- $X$ = variabel kontinu (misal: pengalaman kerja)
- $D$ = variabel dummy (misal: jenis kelamin)

**Interpretasi:**
- Jika $D = 0$: $E(Y) = \beta_0 + \beta_1 X$ (garis regresi kelompok referensi)
- Jika $D = 1$: $E(Y) = (\beta_0 + \beta_2) + \beta_1 X$ (garis regresi kelompok 1)

**Geometri:** Dua garis regresi **sejajar** (slope sama $\beta_1$) dengan intercept berbeda:
- Intercept kelompok 0: $\beta_0$
- Intercept kelompok 1: $\beta_0 + \beta_2$
- Jarak vertikal antar garis: $\beta_2$ (differential intercept)

### 4.2.3 Model dengan Interaksi (Slope Berbeda)

$$Y_i = \beta_0 + \beta_1 X_i + \beta_2 D_i + \beta_3 (X_i \cdot D_i) + \varepsilon_i$$

**Interpretasi:**
- Jika $D = 0$: $E(Y) = \beta_0 + \beta_1 X$ (slope = $\beta_1$)
- Jika $D = 1$: $E(Y) = (\beta_0 + \beta_2) + (\beta_1 + \beta_3) X$ (slope = $\beta_1 + \beta_3$)

**Geometri:** Dua garis regresi dengan intercept DAN slope yang berbeda:
- $\beta_2$ = perbedaan intercept
- $\beta_3$ = perbedaan slope (differential slope / interaction effect)

Jika $\beta_3$ signifikan → ada **interaksi** antara X dan D (pengaruh X terhadap Y berbeda antar kelompok).

---

## 4.3 PENDEKATAN MATRIKS UNTUK REGRESI DUMMY

### 4.3.1 Contoh: 2 Kelompok, 1 Prediktor Kontinu

Model: $Y = \beta_0 + \beta_1 X + \beta_2 D + \varepsilon$

Data:

| i | Y | X | D (Laki-laki=1) |
|---|---|---|---|
| 1 | 20 | 3 | 0 |
| 2 | 25 | 4 | 0 |
| 3 | 22 | 3 | 1 |
| 4 | 30 | 5 | 0 |
| 5 | 28 | 4 | 1 |
| 6 | 35 | 6 | 1 |

**Matriks:**

$$\mathbf{X} = \begin{pmatrix} 1 & 3 & 0 \\ 1 & 4 & 0 \\ 1 & 3 & 1 \\ 1 & 5 & 0 \\ 1 & 4 & 1 \\ 1 & 6 & 1 \end{pmatrix}, \quad \mathbf{Y} = \begin{pmatrix} 20 \\ 25 \\ 22 \\ 30 \\ 28 \\ 35 \end{pmatrix}$$

$$\hat{\boldsymbol{\beta}} = (\mathbf{X}'\mathbf{X})^{-1}\mathbf{X}'\mathbf{Y}$$

Prosedur perhitungan sama seperti regresi biasa. Variabel dummy diperlakukan seperti variabel prediktor lainnya.

### 4.3.2 Matriks untuk Model dengan Interaksi

Model: $Y = \beta_0 + \beta_1 X + \beta_2 D + \beta_3 (X \cdot D) + \varepsilon$

$$\mathbf{X} = \begin{pmatrix} 1 & X_1 & D_1 & X_1 D_1 \\ 1 & X_2 & D_2 & X_2 D_2 \\ \vdots & \vdots & \vdots & \vdots \\ 1 & X_n & D_n & X_n D_n \end{pmatrix}$$

Kolom ke-4 adalah **perkalian elemen-per-elemen** antara kolom X dan kolom D.

---

## 4.4 PENGUJIAN PADA MODEL DUMMY

### 4.4.1 Uji Perbedaan Intercept

$$H_0: \beta_2 = 0 \text{ (tidak ada perbedaan intercept antar kelompok)}$$
$$H_1: \beta_2 \neq 0$$

Statistik uji: $t = \hat{\beta}_2 / SE(\hat{\beta}_2)$

### 4.4.2 Uji Perbedaan Slope (Interaksi)

$$H_0: \beta_3 = 0 \text{ (slope sama untuk kedua kelompok)}$$
$$H_1: \beta_3 \neq 0$$

Statistik uji: $t = \hat{\beta}_3 / SE(\hat{\beta}_3)$

### 4.4.3 Chow Test (Uji Kesamaan Dua Regresi)

Menguji apakah dua kelompok memiliki regresi yang **identik** (intercept DAN slope sama):

$$H_0: \beta_2 = \beta_3 = 0$$
$$H_1: \text{minimal satu } \neq 0$$

**Prosedur:**
1. Estimasi model gabungan (pooled): $SSE_P$ dengan $df_P = n - 2$
2. Estimasi model terpisah per kelompok:
   - Kelompok 1: $SSE_1$ dengan $df_1 = n_1 - 2$
   - Kelompok 2: $SSE_2$ dengan $df_2 = n_2 - 2$
3. $SSE_S = SSE_1 + SSE_2$ dengan $df_S = n - 4$ (model terpisah)

$$F_{Chow} = \frac{(SSE_P - SSE_S) / (df_P - df_S)}{SSE_S / df_S} = \frac{(SSE_P - SSE_1 - SSE_2) / 2}{(SSE_1 + SSE_2) / (n_1 + n_2 - 4)}$$

Di bawah $H_0$: $F \sim F_{2, n_1+n_2-4}$

---

## 4.5 MODEL DUMMY DENGAN BANYAK KATEGORI

### 4.5.1 Contoh: Pengaruh Pendidikan terhadap Gaji

Variabel Pendidikan: SMA, S1, S2, S3 (4 kategori → 3 dummy)

$$D_1 = \begin{cases} 1 & \text{S1} \\ 0 & \text{lain} \end{cases}, \quad D_2 = \begin{cases} 1 & \text{S2} \\ 0 & \text{lain} \end{cases}, \quad D_3 = \begin{cases} 1 & \text{S3} \\ 0 & \text{lain} \end{cases}$$

Model: $Y = \beta_0 + \beta_1 D_1 + \beta_2 D_2 + \beta_3 D_3 + \varepsilon$

**Interpretasi:**
- SMA (referensi): $E(Y) = \beta_0$
- S1: $E(Y) = \beta_0 + \beta_1$ → $\beta_1$ = selisih gaji S1 terhadap SMA
- S2: $E(Y) = \beta_0 + \beta_2$ → $\beta_2$ = selisih gaji S2 terhadap SMA
- S3: $E(Y) = \beta_0 + \beta_3$ → $\beta_3$ = selisih gaji S3 terhadap SMA

### 4.5.2 Matriks untuk Model di Atas (8 pengamatan)

| i | Y (Gaji jt) | Pendidikan | D₁ | D₂ | D₃ |
|---|---|---|---|---|---|
| 1 | 5 | SMA | 0 | 0 | 0 |
| 2 | 6 | SMA | 0 | 0 | 0 |
| 3 | 8 | S1 | 1 | 0 | 0 |
| 4 | 9 | S1 | 1 | 0 | 0 |
| 5 | 12 | S2 | 0 | 1 | 0 |
| 6 | 11 | S2 | 0 | 1 | 0 |
| 7 | 15 | S3 | 0 | 0 | 1 |
| 8 | 16 | S3 | 0 | 0 | 1 |

$$\mathbf{X} = \begin{pmatrix} 1&0&0&0 \\ 1&0&0&0 \\ 1&1&0&0 \\ 1&1&0&0 \\ 1&0&1&0 \\ 1&0&1&0 \\ 1&0&0&1 \\ 1&0&0&1 \end{pmatrix}, \quad \mathbf{Y} = \begin{pmatrix} 5\\6\\8\\9\\12\\11\\15\\16 \end{pmatrix}$$

Hasil: $\hat{\beta}_0 = 5.5$, $\hat{\beta}_1 = 3.0$, $\hat{\beta}_2 = 6.0$, $\hat{\beta}_3 = 10.0$

Interpretasi:
- Rata-rata gaji SMA = 5.5 juta
- Rata-rata gaji S1 = 5.5 + 3.0 = 8.5 juta
- Rata-rata gaji S2 = 5.5 + 6.0 = 11.5 juta
- Rata-rata gaji S3 = 5.5 + 10.0 = 15.5 juta

---

## 4.6 PIECEWISE LINEAR REGRESSION (REGRESI LINIER BERSEGMEN)

### 4.6.1 Konsep

Menggunakan variabel dummy untuk memungkinkan **perubahan slope** pada titik-titik tertentu (knot/breakpoint).

### 4.6.2 Model

Misalkan knot pada $X = c$:

$$Y = \beta_0 + \beta_1 X + \beta_2 (X - c) D + \varepsilon$$

dimana $D = 1$ jika $X > c$, dan $D = 0$ jika $X \leq c$.

**Atau ekuivalen:**

$$Y = \begin{cases} \beta_0 + \beta_1 X + \varepsilon & \text{jika } X \leq c \\ \beta_0 + \beta_1 X + \beta_2(X-c) + \varepsilon = \beta_0 - \beta_2 c + (\beta_1 + \beta_2)X + \varepsilon & \text{jika } X > c \end{cases}$$

- Slope sebelum knot: $\beta_1$
- Slope sesudah knot: $\beta_1 + \beta_2$
- Model kontinu pada titik knot (tidak ada lompatan)

---

# BAGIAN B: REGRESI NONLINIER

## 4.7 PENGERTIAN REGRESI NONLINIER

### 4.7.1 Definisi

**Regresi nonlinier** adalah model regresi dimana parameter ($\beta$) muncul secara **nonlinier** dalam persamaan model.

**Penting:** "Nonlinier" mengacu pada **parameter**, bukan pada variabel!

### 4.7.2 Perbedaan Linier vs Nonlinier

**Model Linier dalam Parameter (meskipun nonlinier dalam X):**
- $Y = \beta_0 + \beta_1 X^2 + \varepsilon$ → Linier! (substitusi $Z = X^2$)
- $Y = \beta_0 + \beta_1 \ln(X) + \varepsilon$ → Linier! (substitusi $Z = \ln X$)
- $Y = \beta_0 + \beta_1 X + \beta_2 X^2 + \varepsilon$ → Linier (polinomial)

**Model Nonlinier dalam Parameter:**
- $Y = \beta_0 e^{\beta_1 X} + \varepsilon$ → Nonlinier! ($\beta_1$ dalam eksponen)
- $Y = \frac{\beta_0}{1 + \beta_1 e^{-\beta_2 X}} + \varepsilon$ → Nonlinier! (logistik)
- $Y = \beta_0 (1 - e^{-\beta_1 X}) + \varepsilon$ → Nonlinier!

### 4.7.3 Model Nonlinier yang Dapat Dilinierkan (Intrinsically Linear)

Beberapa model nonlinier dapat ditransformasi menjadi linier:

| Model Asli | Transformasi | Model Linier |
|-----------|-------------|--------------|
| $Y = \beta_0 X^{\beta_1} \varepsilon$ | $\ln Y = \ln\beta_0 + \beta_1 \ln X + \ln\varepsilon$ | $Y^* = \alpha_0 + \beta_1 X^* + \varepsilon^*$ |
| $Y = \beta_0 e^{\beta_1 X} \varepsilon$ | $\ln Y = \ln\beta_0 + \beta_1 X + \ln\varepsilon$ | $Y^* = \alpha_0 + \beta_1 X + \varepsilon^*$ |
| $Y = \frac{1}{\beta_0 + \beta_1 X + \varepsilon}$ | $\frac{1}{Y} = \beta_0 + \beta_1 X + \varepsilon$ | $Y^* = \beta_0 + \beta_1 X + \varepsilon$ |

**Catatan:** Transformasi mengubah struktur error! Error multiplikatif ($\varepsilon$ pada model power/eksponensial) menjadi aditif setelah log-transformasi.

### 4.7.4 Model Nonlinier Intrinsik (Tidak Dapat Dilinierkan)

Model-model ini **harus** diestimasi dengan metode numerik:

- **Model Michaelis-Menten:** $Y = \frac{\beta_0 X}{\beta_1 + X} + \varepsilon$
- **Model Logistik:** $Y = \frac{\beta_0}{1 + \beta_1 e^{-\beta_2 X}} + \varepsilon$
- **Model Gompertz:** $Y = \beta_0 e^{-\beta_1 e^{-\beta_2 X}} + \varepsilon$
- **Model Asymptotik:** $Y = \beta_0 (1 - e^{-\beta_1(X - \beta_2)}) + \varepsilon$

---

## 4.8 ESTIMASI PARAMETER MODEL NONLINIER

### 4.8.1 Prinsip Least Squares Nonlinier

Minimumkan:

$$S(\boldsymbol{\beta}) = \sum_{i=1}^{n} [Y_i - f(X_i, \boldsymbol{\beta})]^2$$

dimana $f(X_i, \boldsymbol{\beta})$ adalah fungsi nonlinier.

Tidak ada solusi analitik tertutup (closed-form) → gunakan **metode numerik iteratif**.

### 4.8.2 Metode Gauss-Newton

**Ide:** Linearisasi fungsi $f(X, \boldsymbol{\beta})$ menggunakan ekspansi Taylor orde pertama di sekitar taksiran awal $\boldsymbol{\beta}^{(0)}$:

$$f(X_i, \boldsymbol{\beta}) \approx f(X_i, \boldsymbol{\beta}^{(0)}) + \sum_{j=1}^{p} \frac{\partial f(X_i, \boldsymbol{\beta})}{\partial \beta_j}\bigg|_{\boldsymbol{\beta}=\boldsymbol{\beta}^{(0)}} (\beta_j - \beta_j^{(0)})$$

**Notasi:**
- $f_i^{(0)} = f(X_i, \boldsymbol{\beta}^{(0)})$ = nilai fungsi pada taksiran awal
- $\boldsymbol{\delta} = \boldsymbol{\beta} - \boldsymbol{\beta}^{(0)}$ = koreksi parameter
- $\mathbf{F}^{(0)}$ = matriks Jacobian berukuran $n \times p$:

$$F_{ij}^{(0)} = \frac{\partial f(X_i, \boldsymbol{\beta})}{\partial \beta_j}\bigg|_{\boldsymbol{\beta}=\boldsymbol{\beta}^{(0)}}$$

**Pseudo-residual:**

$$\mathbf{z}^{(0)} = \mathbf{Y} - \mathbf{f}^{(0)}$$

**Update:**

$$\hat{\boldsymbol{\delta}} = (\mathbf{F}^{(0)'}\mathbf{F}^{(0)})^{-1}\mathbf{F}^{(0)'}\mathbf{z}^{(0)}$$

$$\boldsymbol{\beta}^{(1)} = \boldsymbol{\beta}^{(0)} + \hat{\boldsymbol{\delta}}$$

**Iterasi:** Ulangi proses di atas hingga konvergen:
$$|\boldsymbol{\beta}^{(m+1)} - \boldsymbol{\beta}^{(m)}| < \epsilon \text{ (toleransi)}$$

### 4.8.3 Algoritma Gauss-Newton Lengkap

```
Input: Data (X, Y), fungsi f, taksiran awal β⁽⁰⁾, toleransi ε
Output: β̂ (estimasi parameter)

1. Set m = 0
2. Hitung f⁽ᵐ⁾ = f(X, β⁽ᵐ⁾) untuk semua i
3. Hitung residual: z⁽ᵐ⁾ = Y - f⁽ᵐ⁾
4. Hitung Jacobian F⁽ᵐ⁾ (turunan parsial)
5. Hitung koreksi: δ = (F'F)⁻¹F'z
6. Update: β⁽ᵐ⁺¹⁾ = β⁽ᵐ⁾ + δ
7. Cek konvergensi: jika |δ| < ε, STOP. Jika tidak, m = m+1, ke langkah 2
```

### 4.8.4 Metode Levenberg-Marquardt

Modifikasi Gauss-Newton yang lebih stabil:

$$\hat{\boldsymbol{\delta}} = (\mathbf{F}'\mathbf{F} + \lambda\mathbf{I})^{-1}\mathbf{F}'\mathbf{z}$$

dimana $\lambda > 0$ adalah parameter damping:
- $\lambda$ besar → langkah kecil (seperti gradient descent)
- $\lambda$ kecil → seperti Gauss-Newton murni
- $\lambda$ diadaptasi secara otomatis setiap iterasi

### 4.8.5 Metode Newton-Raphson

Menggunakan ekspansi Taylor orde kedua (melibatkan matriks Hessian):

$$\boldsymbol{\beta}^{(m+1)} = \boldsymbol{\beta}^{(m)} - \mathbf{H}^{-1}\mathbf{g}$$

dimana:
- $\mathbf{g} = \frac{\partial S}{\partial \boldsymbol{\beta}}$ = vektor gradien
- $\mathbf{H} = \frac{\partial^2 S}{\partial \boldsymbol{\beta} \partial \boldsymbol{\beta}'}$ = matriks Hessian

---

## 4.9 CONTOH: ESTIMASI MODEL EKSPONENSIAL

### Model:

$$Y = \beta_0 e^{\beta_1 X} + \varepsilon$$

### Data:

| i | X | Y |
|---|---|---|
| 1 | 1 | 3.0 |
| 2 | 2 | 4.5 |
| 3 | 3 | 7.0 |
| 4 | 4 | 10.2 |
| 5 | 5 | 15.5 |

### Metode 1: Linearisasi (jika error multiplikatif)

Jika model sebenarnya: $Y = \beta_0 e^{\beta_1 X} \cdot \varepsilon^*$ (error multiplikatif), maka:

$$\ln Y = \ln\beta_0 + \beta_1 X + \ln\varepsilon^*$$

Substitusi: $Y^* = \ln Y$, $\alpha_0 = \ln\beta_0$

| i | X | Y* = ln(Y) |
|---|---|---|
| 1 | 1 | 1.099 |
| 2 | 2 | 1.504 |
| 3 | 3 | 1.946 |
| 4 | 4 | 2.322 |
| 5 | 5 | 2.741 |

Regresi linier: $Y^* = \alpha_0 + \beta_1 X$

$$\hat{\beta}_1 = \frac{n\sum X_i Y_i^* - \sum X_i \sum Y_i^*}{n\sum X_i^2 - (\sum X_i)^2}$$

$\sum X = 15$, $\sum Y^* = 9.612$, $\sum XY^* = 31.437$, $\sum X^2 = 55$

$$\hat{\beta}_1 = \frac{5(31.437) - 15(9.612)}{5(55) - 225} = \frac{157.185 - 144.18}{275 - 225} = \frac{13.005}{50} = 0.2601$$

$$\hat{\alpha}_0 = \bar{Y}^* - \hat{\beta}_1 \bar{X} = 1.9224 - 0.2601(3) = 1.1421$$

$$\hat{\beta}_0 = e^{\hat{\alpha}_0} = e^{1.1421} = 3.133$$

Model: $\hat{Y} = 3.133 \cdot e^{0.2601X}$

### Metode 2: Gauss-Newton (error aditif)

**Iterasi 0:** Gunakan hasil linearisasi sebagai taksiran awal:
$\boldsymbol{\beta}^{(0)} = (3.133, 0.260)'$

**Jacobian:**

$$\frac{\partial f}{\partial \beta_0} = e^{\beta_1 X_i}, \quad \frac{\partial f}{\partial \beta_1} = \beta_0 X_i e^{\beta_1 X_i}$$

Pada $\boldsymbol{\beta}^{(0)}$:

$$\mathbf{F}^{(0)} = \begin{pmatrix} e^{0.260(1)} & 3.133(1)e^{0.260(1)} \\ e^{0.260(2)} & 3.133(2)e^{0.260(2)} \\ e^{0.260(3)} & 3.133(3)e^{0.260(3)} \\ e^{0.260(4)} & 3.133(4)e^{0.260(4)} \\ e^{0.260(5)} & 3.133(5)e^{0.260(5)} \end{pmatrix} = \begin{pmatrix} 1.297 & 4.063 \\ 1.682 & 10.537 \\ 2.181 & 20.499 \\ 2.829 & 35.444 \\ 3.669 & 57.453 \end{pmatrix}$$

**Residual:**

$$\mathbf{z}^{(0)} = \mathbf{Y} - \mathbf{f}^{(0)} = \begin{pmatrix} 3.0 \\ 4.5 \\ 7.0 \\ 10.2 \\ 15.5 \end{pmatrix} - \begin{pmatrix} 4.063 \\ 5.269 \\ 6.832 \\ 8.859 \\ 11.487 \end{pmatrix} = \begin{pmatrix} -1.063 \\ -0.769 \\ 0.168 \\ 1.341 \\ 4.013 \end{pmatrix}$$

**Update:**

$$\hat{\boldsymbol{\delta}} = (\mathbf{F}^{(0)'}\mathbf{F}^{(0)})^{-1}\mathbf{F}^{(0)'}\mathbf{z}^{(0)}$$

$$\boldsymbol{\beta}^{(1)} = \boldsymbol{\beta}^{(0)} + \hat{\boldsymbol{\delta}}$$

(Lanjutkan iterasi hingga konvergen)

---

## 4.10 MODEL-MODEL NONLINIER POPULER

### 4.10.1 Model Pertumbuhan Logistik

$$Y = \frac{K}{1 + ae^{-bX}} + \varepsilon$$

Parameter:
- $K$ = carrying capacity (nilai asimptot atas)
- $a$ = parameter lokasi
- $b$ = laju pertumbuhan

Aplikasi: populasi, penyebaran teknologi, epidemiologi

### 4.10.2 Model Gompertz

$$Y = ae^{-be^{-cX}} + \varepsilon$$

Mirip logistik tetapi asimetris (pertumbuhan awal lebih lambat).

### 4.10.3 Model Power (Cobb-Douglas)

$$Y = \beta_0 X_1^{\beta_1} X_2^{\beta_2} \varepsilon$$

Linearisasi: $\ln Y = \ln\beta_0 + \beta_1 \ln X_1 + \beta_2 \ln X_2 + \ln\varepsilon$

Aplikasi: fungsi produksi ekonomi

### 4.10.4 Model Michaelis-Menten

$$Y = \frac{V_{max} \cdot X}{K_m + X} + \varepsilon$$

Parameter:
- $V_{max}$ = laju maksimum
- $K_m$ = konsentrasi pada setengah $V_{max}$

Aplikasi: kinetika enzim, farmakologi

### 4.10.5 Model Asymptotik

$$Y = \theta_1 - \theta_2 e^{-\theta_3 X} + \varepsilon$$

Parameter:
- $\theta_1$ = asimptot (nilai akhir)
- $\theta_2$ = range (jarak dari awal ke asimptot)
- $\theta_3$ = laju konvergensi

---

## 4.11 INFERENSIA PADA MODEL NONLINIER

### 4.11.1 Estimasi Variansi

$$\hat{\sigma}^2 = \frac{S(\hat{\boldsymbol{\beta}})}{n - p} = \frac{\sum[Y_i - f(X_i, \hat{\boldsymbol{\beta}})]^2}{n - p}$$

### 4.11.2 Variansi Estimator (Aproksimasi)

$$\widehat{Var}(\hat{\boldsymbol{\beta}}) \approx \hat{\sigma}^2 (\hat{\mathbf{F}}'\hat{\mathbf{F}})^{-1}$$

dimana $\hat{\mathbf{F}}$ = Jacobian dievaluasi pada $\hat{\boldsymbol{\beta}}$.

### 4.11.3 Interval Kepercayaan (Aproksimasi)

$$\hat{\beta}_j \pm t_{\alpha/2, n-p} \cdot \sqrt{\hat{\sigma}^2 \cdot [(\hat{\mathbf{F}}'\hat{\mathbf{F}})^{-1}]_{jj}}$$

### 4.11.4 Uji Signifikansi Parameter

$$t_j = \frac{\hat{\beta}_j}{\sqrt{\hat{\sigma}^2 \cdot [(\hat{\mathbf{F}}'\hat{\mathbf{F}})^{-1}]_{jj}}}$$

**Catatan:** Semua inferensia pada model nonlinier bersifat **aproksimasi** (valid untuk n besar/asimptotik).

---

## 4.12 PEMILIHAN NILAI AWAL (STARTING VALUES)

Kualitas konvergensi sangat bergantung pada taksiran awal. Strategi:

### 4.12.1 Metode Grafis
- Plot data dan tebak parameter dari bentuk kurva
- Misal model logistik: K ≈ nilai Y terbesar, tentukan titik belok

### 4.12.2 Linearisasi
- Gunakan transformasi untuk mendapat taksiran awal
- Contoh: model eksponensial → linearisasi dengan log

### 4.12.3 Subset Data
- Gunakan sebagian titik data untuk menghitung parameter secara langsung
- Misal: untuk $Y = \theta_1(1-e^{-\theta_2 X})$, gunakan 2 titik data untuk 2 persamaan → selesaikan

### 4.12.4 Grid Search
- Evaluasi SSE pada beberapa kombinasi parameter
- Pilih kombinasi dengan SSE terkecil sebagai starting value

---

## 4.13 GOODNESS OF FIT MODEL NONLINIER

### 4.13.1 Pseudo R²

$$R^2_{pseudo} = 1 - \frac{\sum(Y_i - \hat{Y}_i)^2}{\sum(Y_i - \bar{Y})^2} = 1 - \frac{SSE}{SST}$$

**Catatan:** Dekomposisi SST = SSR + SSE **tidak selalu berlaku** untuk model nonlinier! Sehingga $R^2$ bisa negatif.

### 4.13.2 Kriteria Informasi

$$AIC = n \ln(SSE/n) + 2p$$

$$BIC = n \ln(SSE/n) + p \ln(n)$$

Model yang lebih baik memiliki AIC/BIC lebih kecil.

---

## 4.14 RINGKASAN RUMUS PENTING

| No | Rumus | Keterangan |
|----|-------|-----------|
| 1 | $k$ kategori → $(k-1)$ dummy | Aturan dummy |
| 2 | $Y = \beta_0 + \beta_1 X + \beta_2 D + \beta_3(XD) + \varepsilon$ | Model interaksi |
| 3 | $\hat{\boldsymbol{\delta}} = (\mathbf{F}'\mathbf{F})^{-1}\mathbf{F}'\mathbf{z}$ | Update Gauss-Newton |
| 4 | $\boldsymbol{\beta}^{(m+1)} = \boldsymbol{\beta}^{(m)} + \hat{\boldsymbol{\delta}}$ | Iterasi |
| 5 | $\widehat{Var}(\hat{\boldsymbol{\beta}}) \approx \hat{\sigma}^2(\hat{\mathbf{F}}'\hat{\mathbf{F}})^{-1}$ | Variansi estimator nonlinier |

---

## LATIHAN

1. Sebuah perusahaan ingin memodelkan gaji (Y) berdasarkan pengalaman kerja (X₁, tahun) dan divisi (Keuangan, Marketing, IT). Tuliskan model regresi dengan variabel dummy dan interpretasikan parameternya.

2. Dari model $Y = \beta_0 + \beta_1 X + \beta_2 D + \beta_3(XD) + \varepsilon$, jika diperoleh $\hat{\beta}_0 = 10$, $\hat{\beta}_1 = 2.5$, $\hat{\beta}_2 = 3$, $\hat{\beta}_3 = -0.8$:
   a) Tuliskan persamaan regresi untuk masing-masing kelompok
   b) Gambarkan kedua garis regresi
   c) Tentukan pada nilai X berapa kedua garis berpotongan

3. Model pertumbuhan bakteri: $Y = 500/(1 + 50e^{-0.3t})$. Tentukan:
   a) Populasi awal (t=0)
   b) Carrying capacity
   c) Waktu saat populasi mencapai setengah carrying capacity

4. Lakukan satu iterasi Gauss-Newton pada model $Y = \beta_0(1-e^{-\beta_1 X})$ dengan:
   - Data: (1, 2.5), (2, 4.0), (3, 4.8), (4, 5.0)
   - Taksiran awal: $\beta_0^{(0)} = 5.5$, $\beta_1^{(0)} = 0.5$

5. Jelaskan perbedaan antara model nonlinier yang dapat dilinierkan (intrinsically linear) dan yang tidak dapat dilinierkan (intrinsically nonlinear). Berikan contoh masing-masing.

---

*Referensi:*
- *Draper, N. dan H. Smith, Applied Regression Analysis, Second Edition, 1998.*
- *Montgomery, D.C. dan Peck, E.A. (1982) Introduction to Linear Regression Analysis, John Wiley and Sons Inc, New York.*
