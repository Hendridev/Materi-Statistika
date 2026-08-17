# MINGGU 6: MODEL LOG-LINEAR DUA DIMENSI

## Mata Kuliah: Pemodelan Statistika (SD234306)
## Institut Teknologi Sepuluh Nopember

---

## 6.1 PENDAHULUAN

### 6.1.1 Mengapa Model Log-Linear?

Pada Minggu 5, kita menganalisis tabel kontingensi dengan uji Chi-Square dan Likelihood Ratio. Pendekatan tersebut hanya menguji ada/tidaknya hubungan (independen vs tidak independen), tetapi **tidak memodelkan** struktur hubungannya.

**Model Log-Linear** memberikan kerangka pemodelan yang lebih kaya:
- Memodelkan frekuensi sel sebagai fungsi dari efek variabel
- Memungkinkan berbagai struktur asosiasi
- Bisa dibandingkan beberapa model (model selection)
- Merupakan analogi ANOVA untuk data kategorikal
- Bersifat **additif** dalam skala logaritmik

### 6.1.2 Hubungan dengan Metode Lain

| Metode | Data Respon | Prediktor |
|--------|-------------|-----------|
| ANOVA | Kontinu | Kategorikal |
| Regresi | Kontinu | Kontinu/Kategorikal |
| Log-Linear | Frekuensi (count) | Kategorikal |
| Regresi Logistik | Biner/Kategorikal | Kontinu/Kategorikal |

**Catatan:** Model log-linear memperlakukan **semua variabel secara simetris** (tidak membedakan respon dan prediktor). Berbeda dengan regresi logistik yang memiliki variabel respon yang jelas.

### 6.1.3 Distribusi yang Mendasari

**Distribusi Poisson:**

Jika total $n$ **tidak** fixed, maka setiap sel $n_{ij}$ diasumsikan berdistribusi Poisson:

$$n_{ij} \sim Poisson(\mu_{ij})$$

$$P(n_{ij} = k) = \frac{e^{-\mu_{ij}} \mu_{ij}^k}{k!}$$

**Distribusi Multinomial:**

Jika total $n$ **fixed** (sampling multinomial), maka:

$$(n_{11}, n_{12}, ..., n_{IJ}) \sim Multinomial(n; \pi_{11}, \pi_{12}, ..., \pi_{IJ})$$

dimana $\mu_{ij} = n \cdot \pi_{ij}$

**Penting:** Untuk model log-linear, inferensia identik untuk kedua sampling scheme (Birch's theorem).

---

## 6.2 MODEL LOG-LINEAR UNTUK TABEL DUA DIMENSI

### 6.2.1 Model Umum

Untuk tabel $I \times J$ dengan variabel X (baris) dan Y (kolom), model log-linear menuliskan logaritma frekuensi harapan sebagai:

$$\boxed{\ln(\mu_{ij}) = \lambda + \lambda_i^X + \lambda_j^Y + \lambda_{ij}^{XY}}$$

Dimana:
- $\mu_{ij} = E(n_{ij})$ = frekuensi harapan sel (i,j)
- $\lambda$ = efek keseluruhan (grand mean pada skala log)
- $\lambda_i^X$ = efek utama variabel X kategori ke-i
- $\lambda_j^Y$ = efek utama variabel Y kategori ke-j
- $\lambda_{ij}^{XY}$ = efek interaksi antara X=i dan Y=j

### 6.2.2 Analogi dengan ANOVA

| ANOVA (data kontinu) | Log-Linear (data frekuensi) |
|---------------------|---------------------------|
| $Y_{ij} = \mu + \alpha_i + \beta_j + (\alpha\beta)_{ij} + \varepsilon$ | $\ln\mu_{ij} = \lambda + \lambda_i^X + \lambda_j^Y + \lambda_{ij}^{XY}$ |
| Efek utama faktor A: $\alpha_i$ | Efek utama X: $\lambda_i^X$ |
| Efek utama faktor B: $\beta_j$ | Efek utama Y: $\lambda_j^Y$ |
| Interaksi: $(\alpha\beta)_{ij}$ | Interaksi: $\lambda_{ij}^{XY}$ |

### 6.2.3 Constraint (Identifikasi Parameter)

Karena parameter berlebih (overparameterized), diperlukan constraint. Dua pilihan umum:

**a) Sum-to-zero constraint:**

$$\sum_i \lambda_i^X = 0, \quad \sum_j \lambda_j^Y = 0$$

$$\sum_i \lambda_{ij}^{XY} = 0 \text{ untuk semua } j, \quad \sum_j \lambda_{ij}^{XY} = 0 \text{ untuk semua } i$$

**b) Corner-point constraint (set referensi = 0):**

$$\lambda_I^X = 0, \quad \lambda_J^Y = 0, \quad \lambda_{iJ}^{XY} = 0, \quad \lambda_{Ij}^{XY} = 0$$

### 6.2.4 Jumlah Parameter

Untuk tabel $I \times J$:
- $\lambda$: 1 parameter
- $\lambda_i^X$: $I - 1$ parameter bebas (karena constraint)
- $\lambda_j^Y$: $J - 1$ parameter bebas
- $\lambda_{ij}^{XY}$: $(I-1)(J-1)$ parameter bebas

**Total:** $1 + (I-1) + (J-1) + (I-1)(J-1) = IJ$ parameter = jumlah sel

Model saturated (jenuh) → fit sempurna, $G^2 = 0$, df = 0.

---

## 6.3 HIERARKI MODEL DUA DIMENSI

### 6.3.1 Model Saturated (Jenuh): $(XY)$

$$\ln\mu_{ij} = \lambda + \lambda_i^X + \lambda_j^Y + \lambda_{ij}^{XY}$$

- Notasi ringkas: $(XY)$ atau $[XY]$
- Fit sempurna: $\hat{\mu}_{ij} = n_{ij}$
- df = 0, $G^2 = 0$
- Tidak berguna untuk inferensia (terlalu banyak parameter)

### 6.3.2 Model Independensi: $(X, Y)$

$$\ln\mu_{ij} = \lambda + \lambda_i^X + \lambda_j^Y$$

- Notasi ringkas: $(X, Y)$ atau $[X][Y]$
- **Tidak ada interaksi** → X dan Y independen
- $\hat{\mu}_{ij} = n_{i+} \cdot n_{+j} / n$ (sama dengan expected frequency pada uji chi-square!)
- df = $(I-1)(J-1)$

**Implikasi independensi:**

Jika $\lambda_{ij}^{XY} = 0$ untuk semua (i,j), maka:

$$\ln\mu_{ij} = \lambda + \lambda_i^X + \lambda_j^Y$$

$$\mu_{ij} = e^{\lambda} \cdot e^{\lambda_i^X} \cdot e^{\lambda_j^Y}$$

$$\mu_{ij} = \frac{\mu_{i+} \cdot \mu_{+j}}{\mu_{++}}$$

Ini adalah definisi **independensi statistik**: frekuensi harapan = produk marginal dibagi total.

### 6.3.3 Hierarki Lengkap

Untuk tabel dua dimensi, hanya ada 2 model bermakna:

```
Model Saturated: (XY) ← df = 0
    ↓ hapus interaksi
Model Independensi: (X, Y) ← df = (I-1)(J-1)
```

**Prinsip Hierarki:** Jika interaksi $\lambda_{ij}^{XY}$ ada dalam model, maka efek utama $\lambda_i^X$ dan $\lambda_j^Y$ juga **harus** ada.

---

## 6.4 ESTIMASI PARAMETER

### 6.4.1 Maximum Likelihood Estimation (MLE)

Untuk sampling Poisson, likelihood:

$$L(\boldsymbol{\mu}) = \prod_{i,j} \frac{e^{-\mu_{ij}} \mu_{ij}^{n_{ij}}}{n_{ij}!}$$

Log-likelihood:

$$\ell(\boldsymbol{\mu}) = \sum_{i,j} [n_{ij} \ln\mu_{ij} - \mu_{ij}] - \sum_{i,j}\ln(n_{ij}!)$$

### 6.4.2 MLE untuk Model Saturated

$$\hat{\mu}_{ij} = n_{ij}$$

(Frekuensi harapan = frekuensi observasi)

### 6.4.3 MLE untuk Model Independensi

$$\hat{\mu}_{ij} = \frac{n_{i+} \cdot n_{+j}}{n}$$

**Sifat MLE:** Marginal model = Marginal data
- $\hat{\mu}_{i+} = n_{i+}$ (marginal baris sama)
- $\hat{\mu}_{+j} = n_{+j}$ (marginal kolom sama)

### 6.4.4 Estimasi Parameter Model Saturated

Dengan sum-to-zero constraint:

$$\hat{\lambda} = \frac{1}{IJ}\sum_i\sum_j \ln n_{ij} = \overline{\ln n}$$

$$\hat{\lambda}_i^X = \frac{1}{J}\sum_j \ln n_{ij} - \hat{\lambda} = \overline{\ln n_{i\cdot}} - \overline{\ln n}$$

$$\hat{\lambda}_j^Y = \frac{1}{I}\sum_i \ln n_{ij} - \hat{\lambda} = \overline{\ln n_{\cdot j}} - \overline{\ln n}$$

$$\hat{\lambda}_{ij}^{XY} = \ln n_{ij} - \overline{\ln n_{i\cdot}} - \overline{\ln n_{\cdot j}} + \overline{\ln n}$$

Dimana:
- $\overline{\ln n} = \frac{1}{IJ}\sum_i\sum_j \ln n_{ij}$ (rata-rata keseluruhan dari log frekuensi)
- $\overline{\ln n_{i\cdot}} = \frac{1}{J}\sum_j \ln n_{ij}$ (rata-rata baris ke-i dari log frekuensi)
- $\overline{\ln n_{\cdot j}} = \frac{1}{I}\sum_i \ln n_{ij}$ (rata-rata kolom ke-j dari log frekuensi)

### 6.4.5 Interpretasi Parameter Interaksi melalui Odds Ratio

**Hubungan kunci antara log-linear parameter dan odds ratio:**

Untuk tabel 2×2 dengan constraint sum-to-zero:

$$\ln(OR) = \ln\frac{\mu_{11}\mu_{22}}{\mu_{12}\mu_{21}} = 4\lambda_{11}^{XY}$$

Secara umum, **local log-odds ratio:**

$$\ln\theta_{ij} = \ln\frac{\mu_{ij}\mu_{i+1,j+1}}{\mu_{i,j+1}\mu_{i+1,j}} = \lambda_{ij}^{XY} - \lambda_{i,j+1}^{XY} - \lambda_{i+1,j}^{XY} + \lambda_{i+1,j+1}^{XY}$$

**Implikasi:** $\lambda_{ij}^{XY} = 0$ untuk semua (i,j) ⟺ semua odds ratio = 1 ⟺ **independensi**.

---

## 6.5 GOODNESS OF FIT

### 6.5.1 Deviance (Likelihood Ratio Statistic)

$$\boxed{G^2 = 2\sum_{i}\sum_{j} n_{ij} \ln\left(\frac{n_{ij}}{\hat{\mu}_{ij}}\right)}$$

Di bawah $H_0$ (model benar): $G^2 \sim \chi^2_{df}$ (asymptotik)

### 6.5.2 Pearson Chi-Square

$$X^2 = \sum_i\sum_j \frac{(n_{ij} - \hat{\mu}_{ij})^2}{\hat{\mu}_{ij}}$$

Di bawah $H_0$: $X^2 \sim \chi^2_{df}$

### 6.5.3 Derajat Bebas

$$df = \text{jumlah sel} - \text{jumlah parameter bebas}$$

| Model | Jumlah Parameter | df |
|-------|-----------------|-----|
| Saturated $(XY)$ | $IJ$ | $0$ |
| Independensi $(X,Y)$ | $1 + (I-1) + (J-1) = I+J-1$ | $IJ - I - J + 1 = (I-1)(J-1)$ |

### 6.5.4 Interpretasi Goodness of Fit

- **p-value besar** (G² kecil relatif terhadap df): Model cocok (fit baik)
- **p-value kecil** (G² besar): Model tidak cocok → perlu model yang lebih kompleks

### 6.5.5 Dekomposisi G² (Sifat Additif)

Salah satu keunggulan $G^2$ dibanding $X^2$: **dapat didekomposisi**.

$$G^2(X,Y) = G^2(XY) + [G^2(X,Y) - G^2(XY)]$$

$$G^2_{\text{independensi}} = 0 + G^2_{\text{conditional}}$$

Untuk membandingkan model nested:

$$\Delta G^2 = G^2_{\text{reduced}} - G^2_{\text{full}}$$

$$\Delta df = df_{\text{reduced}} - df_{\text{full}}$$

Di bawah $H_0$ (model reduced cukup): $\Delta G^2 \sim \chi^2_{\Delta df}$

---

## 6.6 CONTOH LENGKAP: TABEL 2 × 2

### Data: Hubungan Jenis Kelamin dan Preferensi Partai

|  | Partai A | Partai B | Total |
|--|--|--|--|
| Laki-laki | 40 | 60 | 100 |
| Perempuan | 55 | 45 | 100 |
| Total | 95 | 105 | 200 |

### 6.6.1 Model Saturated $(XY)$

$\hat{\mu}_{ij} = n_{ij}$

Hitung parameter (sum-to-zero):

$$\hat{\lambda} = \frac{1}{4}(\ln 40 + \ln 60 + \ln 55 + \ln 45)$$
$$= \frac{1}{4}(3.689 + 4.094 + 4.007 + 3.807) = \frac{15.597}{4} = 3.899$$

$$\hat{\lambda}_1^X = \frac{1}{2}(\ln 40 + \ln 60) - 3.899 = \frac{3.689 + 4.094}{2} - 3.899 = 3.892 - 3.899 = -0.007$$

$$\hat{\lambda}_2^X = \frac{1}{2}(\ln 55 + \ln 45) - 3.899 = \frac{4.007 + 3.807}{2} - 3.899 = 3.907 - 3.899 = 0.008$$

(Verifikasi: $\hat{\lambda}_1^X + \hat{\lambda}_2^X = -0.007 + 0.008 \approx 0$ ✓)

$$\hat{\lambda}_1^Y = \frac{1}{2}(\ln 40 + \ln 55) - 3.899 = \frac{3.689 + 4.007}{2} - 3.899 = 3.848 - 3.899 = -0.051$$

$$\hat{\lambda}_2^Y = \frac{1}{2}(\ln 60 + \ln 45) - 3.899 = \frac{4.094 + 3.807}{2} - 3.899 = 3.951 - 3.899 = 0.052$$

$$\hat{\lambda}_{11}^{XY} = \ln 40 - 3.892 - 3.848 + 3.899 = 3.689 - 3.841 = -0.152$$

Verifikasi melalui OR:

$$\ln(OR) = \ln\frac{40 \times 45}{60 \times 55} = \ln\frac{1800}{3300} = \ln(0.545) = -0.606$$

$$4\hat{\lambda}_{11}^{XY} = 4 \times (-0.152) = -0.608 \approx -0.606 \quad \checkmark$$

### 6.6.2 Model Independensi $(X, Y)$

$\hat{\mu}_{ij} = n_{i+} \cdot n_{+j} / n$:

$\hat{\mu}_{11} = 100 \times 95 / 200 = 47.5$

$\hat{\mu}_{12} = 100 \times 105 / 200 = 52.5$

$\hat{\mu}_{21} = 100 \times 95 / 200 = 47.5$

$\hat{\mu}_{22} = 100 \times 105 / 200 = 52.5$

### 6.6.3 Goodness of Fit untuk Model Independensi

$$G^2 = 2\left[40\ln\frac{40}{47.5} + 60\ln\frac{60}{52.5} + 55\ln\frac{55}{47.5} + 45\ln\frac{45}{52.5}\right]$$

$$= 2[40(-0.172) + 60(0.134) + 55(0.147) + 45(-0.154)]$$

$$= 2[-6.88 + 8.04 + 8.09 - 6.93]$$

$$= 2[2.32] = 4.64$$

$df = (2-1)(2-1) = 1$

$\chi^2_{0.05, 1} = 3.841$

Karena $G^2 = 4.64 > 3.841$, **tolak model independensi** → ada asosiasi antara jenis kelamin dan preferensi partai.

---

## 6.7 CONTOH LENGKAP: TABEL 2 × 3

### Data: Hubungan Status Ekonomi dan Tingkat Pendidikan

|  | SD | SMA | S1+ | Total |
|--|--|--|--|--|
| Rendah | 50 | 30 | 10 | 90 |
| Tinggi | 15 | 35 | 40 | 90 |
| Total | 65 | 65 | 50 | 180 |

### 6.7.1 Model Independensi

$$\hat{\mu}_{ij} = \frac{n_{i+} \cdot n_{+j}}{n}$$

| | SD | SMA | S1+ |
|--|--|--|--|
| Rendah | $90×65/180 = 32.5$ | $90×65/180 = 32.5$ | $90×50/180 = 25.0$ |
| Tinggi | $90×65/180 = 32.5$ | $90×65/180 = 32.5$ | $90×50/180 = 25.0$ |

### 6.7.2 Goodness of Fit

$$G^2 = 2\left[50\ln\frac{50}{32.5} + 30\ln\frac{30}{32.5} + 10\ln\frac{10}{25} + 15\ln\frac{15}{32.5} + 35\ln\frac{35}{32.5} + 40\ln\frac{40}{25}\right]$$

$$= 2[50(0.431) + 30(-0.080) + 10(-0.916) + 15(-0.773) + 35(0.074) + 40(0.470)]$$

$$= 2[21.55 - 2.40 - 9.16 - 11.60 + 2.59 + 18.80]$$

$$= 2[19.78] = 39.56$$

$df = (2-1)(3-1) = 2$

$\chi^2_{0.05, 2} = 5.991$

Karena $39.56 > 5.991$, **tolak model independensi** → ada hubungan sangat signifikan antara status ekonomi dan pendidikan.

### 6.7.3 Parameter Model Saturated

Hitung $\hat{\lambda}_{ij}^{XY}$ untuk menganalisis pola asosiasi:

$$\overline{\ln n} = \frac{1}{6}(\ln50 + \ln30 + \ln10 + \ln15 + \ln35 + \ln40)$$
$$= \frac{1}{6}(3.912 + 3.401 + 2.303 + 2.708 + 3.555 + 3.689) = \frac{19.568}{6} = 3.261$$

$$\overline{\ln n_{1\cdot}} = \frac{1}{3}(3.912 + 3.401 + 2.303) = 3.205$$

$$\overline{\ln n_{2\cdot}} = \frac{1}{3}(2.708 + 3.555 + 3.689) = 3.317$$

$$\overline{\ln n_{\cdot 1}} = \frac{1}{2}(3.912 + 2.708) = 3.310$$

$$\overline{\ln n_{\cdot 2}} = \frac{1}{2}(3.401 + 3.555) = 3.478$$

$$\overline{\ln n_{\cdot 3}} = \frac{1}{2}(2.303 + 3.689) = 2.996$$

**Interaksi:**

$$\hat{\lambda}_{11}^{XY} = \ln 50 - \overline{\ln n_{1\cdot}} - \overline{\ln n_{\cdot 1}} + \overline{\ln n} = 3.912 - 3.205 - 3.310 + 3.261 = 0.658$$

$$\hat{\lambda}_{12}^{XY} = \ln 30 - 3.205 - 3.478 + 3.261 = 3.401 - 3.422 = -0.021$$

$$\hat{\lambda}_{13}^{XY} = \ln 10 - 3.205 - 2.996 + 3.261 = 2.303 - 2.940 = -0.637$$

$$\hat{\lambda}_{21}^{XY} = \ln 15 - 3.317 - 3.310 + 3.261 = 2.708 - 3.366 = -0.658$$

$$\hat{\lambda}_{22}^{XY} = \ln 35 - 3.317 - 3.478 + 3.261 = 3.555 - 3.534 = 0.021$$

$$\hat{\lambda}_{23}^{XY} = \ln 40 - 3.317 - 2.996 + 3.261 = 3.689 - 3.052 = 0.637$$

**Verifikasi:**
- $\hat{\lambda}_{11}^{XY} + \hat{\lambda}_{12}^{XY} + \hat{\lambda}_{13}^{XY} = 0.658 - 0.021 - 0.637 = 0$ ✓
- $\hat{\lambda}_{11}^{XY} + \hat{\lambda}_{21}^{XY} = 0.658 + (-0.658) = 0$ ✓

**Interpretasi:**
- $\hat{\lambda}_{11}^{XY} = 0.658 > 0$: Frekuensi (Rendah, SD) **lebih besar** dari yang diharapkan di bawah independensi
- $\hat{\lambda}_{13}^{XY} = -0.637 < 0$: Frekuensi (Rendah, S1+) **lebih kecil** dari yang diharapkan
- $\hat{\lambda}_{23}^{XY} = 0.637 > 0$: Frekuensi (Tinggi, S1+) **lebih besar** dari yang diharapkan

Pola jelas: Status ekonomi rendah berasosiasi dengan pendidikan rendah, dan sebaliknya.

---

## 6.8 MODEL LOG-LINEAR DENGAN PREDIKTOR KONTINU

### 6.8.1 Model dengan Skor (Score)

Jika salah satu variabel bersifat ordinal, kita bisa memasukkan skor numerik:

$$\ln\mu_{ij} = \lambda + \lambda_i^X + \lambda_j^Y + \beta \cdot u_i \cdot v_j$$

dimana:
- $u_i$ = skor yang diberikan pada kategori baris ke-i
- $v_j$ = skor yang diberikan pada kategori kolom ke-j
- $\beta$ = parameter asosiasi tunggal (menggantikan $(I-1)(J-1)$ parameter interaksi)

### 6.8.2 Model Linear-by-Linear Association

Untuk kedua variabel ordinal:

$$\ln\mu_{ij} = \lambda + \lambda_i^X + \lambda_j^Y + \beta \cdot u_i \cdot v_j$$

- $\beta > 0$: asosiasi positif (semakin tinggi X, semakin tinggi Y)
- $\beta < 0$: asosiasi negatif
- $\beta = 0$: independensi

**Derajat bebas:** $df = (I-1)(J-1) - 1$

(Satu parameter $\beta$ menggantikan $(I-1)(J-1)$ parameter interaksi, sehingga df berkurang 1 dari model independensi)

### 6.8.3 Hubungan dengan Local Odds Ratio

Untuk model linear-by-linear:

$$\ln\theta_{ij} = \beta(u_{i+1} - u_i)(v_{j+1} - v_j)$$

Jika skor berurutan (1, 2, 3, ...): $\ln\theta_{ij} = \beta$ untuk semua (i,j) → **uniform association**.

---

## 6.9 MODEL LOG-LINEAR DENGAN PREDIKTOR DISKRIT

### 6.9.1 Hubungan dengan Regresi Logistik (Tabel 2×J)

Untuk tabel 2 × J, jika Y biner (I=2), model log-linear equivalen dengan regresi logistik.

**Model log-linear saturated:**
$$\ln\mu_{ij} = \lambda + \lambda_i^X + \lambda_j^Y + \lambda_{ij}^{XY}$$

**Equivalen dengan logit model:**
$$\ln\frac{\mu_{1j}}{\mu_{2j}} = \ln\frac{\pi_{1|j}}{\pi_{2|j}} = (\lambda_1^X - \lambda_2^X) + (\lambda_{1j}^{XY} - \lambda_{2j}^{XY})$$

$$\text{logit}(\pi_{1|j}) = \alpha + \beta_j$$

### 6.9.2 Contoh: Tabel dengan Prediktor Ordinal

Data: Dosis obat (rendah, sedang, tinggi) vs Respon (membaik, tidak)

|  | Membaik | Tidak | Total |
|--|--|--|--|
| Rendah (u=1) | 10 | 40 | 50 |
| Sedang (u=2) | 25 | 25 | 50 |
| Tinggi (u=3) | 35 | 15 | 50 |
| Total | 70 | 80 | 150 |

**Model independensi:** $G^2 = ?$ (hitung)

**Model linear-by-linear:** $\ln\mu_{ij} = \lambda + \lambda_i^X + \lambda_j^Y + \beta \cdot u_i \cdot v_j$

dengan $u_i = i$ (skor dosis) dan $v_j = (1, 0)$ atau $(1, -1)$ (skor respon).

---

## 6.10 ITERATIVE PROPORTIONAL FITTING (IPF)

### 6.10.1 Pengertian

Untuk model yang lebih kompleks (Minggu 7), MLE tidak selalu punya closed form. Algoritma **Iterative Proportional Fitting (IPF)** digunakan untuk menghitung $\hat{\mu}_{ij}$.

### 6.10.2 Prinsip

IPF menyesuaikan frekuensi harapan secara iteratif agar memenuhi constraint marginal yang ditentukan oleh model.

### 6.10.3 Algoritma untuk Model Independensi (Ilustrasi)

Meskipun model independensi punya closed form, kita ilustrasikan IPF:

**Starting values:** $\hat{\mu}_{ij}^{(0)} = 1$ untuk semua sel

**Iterasi:**
1. Sesuaikan marginal baris: $\hat{\mu}_{ij}^{(1)} = \hat{\mu}_{ij}^{(0)} \cdot \frac{n_{i+}}{\hat{\mu}_{i+}^{(0)}}$
2. Sesuaikan marginal kolom: $\hat{\mu}_{ij}^{(2)} = \hat{\mu}_{ij}^{(1)} \cdot \frac{n_{+j}}{\hat{\mu}_{+j}^{(1)}}$
3. Ulangi hingga konvergen

**Konvergensi:** Dijamin konvergen ke MLE yang unik.

---

## 6.11 PEMILIHAN MODEL (MODEL SELECTION)

### 6.11.1 Menggunakan G² (Deviance)

Bandingkan $G^2$ dan df untuk setiap model. Model yang baik:
- p-value > α (model fit)
- Parsimoni (sesedikit mungkin parameter)

### 6.11.2 Uji Model Nested

Untuk membandingkan Model 1 (reduced) vs Model 2 (full):

$$\Delta G^2 = G^2_1 - G^2_2$$
$$\Delta df = df_1 - df_2$$

Di bawah $H_0$ (model 1 cukup): $\Delta G^2 \sim \chi^2_{\Delta df}$

### 6.11.3 AIC dan BIC

$$AIC = G^2 - 2 \cdot df$$

$$BIC = G^2 - \ln(n) \cdot df$$

Model terbaik: AIC/BIC **terkecil** (bisa negatif).

---

## 6.12 STANDARDIZED RESIDUALS

### 6.12.1 Adjusted Residual

$$r_{adj,ij} = \frac{n_{ij} - \hat{\mu}_{ij}}{\sqrt{\hat{\mu}_{ij}(1 - \hat{p}_{i+})(1 - \hat{p}_{+j})}}$$

dimana $\hat{p}_{i+} = n_{i+}/n$ dan $\hat{p}_{+j} = n_{+j}/n$.

Secara aproksimasi $r_{adj,ij} \sim N(0,1)$ → gunakan sebagai diagnostik:
- $|r_{adj,ij}| > 2$: sel tersebut berkontribusi besar pada ketidakcocokan model
- $|r_{adj,ij}| > 3$: sangat signifikan

### 6.12.2 Pearson Residual

$$r_{ij} = \frac{n_{ij} - \hat{\mu}_{ij}}{\sqrt{\hat{\mu}_{ij}}}$$

Kontribusi sel terhadap $X^2$: $(r_{ij})^2$

### 6.12.3 Deviance Residual

$$d_{ij} = sign(n_{ij} - \hat{\mu}_{ij}) \cdot \sqrt{2 \cdot n_{ij} \cdot \ln(n_{ij}/\hat{\mu}_{ij})}$$

Kontribusi sel terhadap $G^2$: $(d_{ij})^2$

---

## 6.13 RINGKASAN RUMUS PENTING

| No | Rumus | Keterangan |
|----|-------|-----------|
| 1 | $\ln\mu_{ij} = \lambda + \lambda_i^X + \lambda_j^Y + \lambda_{ij}^{XY}$ | Model saturated |
| 2 | $\ln\mu_{ij} = \lambda + \lambda_i^X + \lambda_j^Y$ | Model independensi |
| 3 | $\hat{\mu}_{ij} = n_{i+}n_{+j}/n$ | MLE model independensi |
| 4 | $G^2 = 2\sum n_{ij}\ln(n_{ij}/\hat{\mu}_{ij})$ | Deviance |
| 5 | $df = (I-1)(J-1)$ | df model independensi |
| 6 | $\ln(OR) = 4\hat{\lambda}_{11}^{XY}$ | Hubungan OR dan interaksi (2×2) |
| 7 | $\Delta G^2 = G^2_{reduced} - G^2_{full}$ | Uji model nested |
| 8 | $\hat{\lambda}_{ij}^{XY} = \ln n_{ij} - \overline{\ln n_{i\cdot}} - \overline{\ln n_{\cdot j}} + \overline{\ln n}$ | Estimasi interaksi |

---

## LATIHAN

1. Diberikan tabel 2×3:

|  | Kota | Pinggiran | Desa |
|--|--|--|--|
| Setuju | 80 | 50 | 30 |
| Tidak Setuju | 40 | 55 | 45 |

   a) Hitung $\hat{\mu}_{ij}$ di bawah model independensi
   b) Hitung $G^2$ dan $X^2$, tentukan apakah model independensi cocok
   c) Hitung semua parameter $\hat{\lambda}_{ij}^{XY}$ dari model saturated
   d) Verifikasi hubungan antara $\hat{\lambda}_{ij}^{XY}$ dan local odds ratio

2. Untuk tabel berikut, fit model linear-by-linear association:

| Pendapatan \ Kepuasan | Rendah | Sedang | Tinggi |
|--|--|--|--|
| Rendah | 20 | 25 | 5 |
| Sedang | 10 | 30 | 20 |
| Tinggi | 5 | 20 | 30 |

   Gunakan skor $u_i = v_j = (1, 2, 3)$.

3. Jelaskan mengapa $G^2$ lebih disukai daripada $X^2$ dalam konteks model log-linear. Apa sifat additif yang dimiliki $G^2$?

4. Buktikan bahwa model log-linear independensi menghasilkan $\hat{\mu}_{ij} = n_{i+}n_{+j}/n$.

5. Sebuah model independensi menghasilkan $G^2 = 8.5$ dengan df = 4. Model saturated memiliki $G^2 = 0$ dengan df = 0. Sebuah model intermediate menghasilkan $G^2 = 2.1$ dengan df = 2. 
   a) Uji apakah model independensi cocok (α = 0.05)
   b) Uji apakah model intermediate signifikan lebih baik dari model independensi
   c) Apakah parameter tambahan pada model intermediate diperlukan?

---

*Referensi:*
- *Alan Agresti, Categorical Data Analysis. Hoboken, New Jersey: A John Wiley & Sons, Inc, 2013. Bab 9, Bab 10.*
- *Everitt B. S., The Analysis of Contingency Tables-Springer US, Monographs on Applied Probability and Statistics, 1977. Bab 7.*
