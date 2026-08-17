# -*- coding: utf-8 -*-
"""Week 1: Regresi Linier Sederhana & Berganda - detailed derivations."""
from pptx_engine import *

d = Deck(footer="Pemodelan Statistika (SD234306)  |  Minggu 1 - Regresi Linier  |  ITS Sains Data")

# ---------- Title ----------
d.title_slide(
    ["MINGGU 1", "Analisis Regresi Linier Sederhana & Berganda"],
    ["Pemodelan Statistika (SD234306)", "Program Studi Sains Data - Institut Teknologi Sepuluh Nopember",
     "Estimasi OLS - Pendekatan Matriks - Prediksi - Praktik Python"])

# ---------- Peta materi ----------
d.content("Peta Materi Pertemuan 1", [
    H("Tujuan Pembelajaran (Sub-CPMK)"),
    B("Memahami perbedaan & hubungan analisis regresi dan korelasi"),
    B("Memahami definisi model regresi linier sederhana & berganda"),
    B("Menghitung penaksir parameter (OLS) dan penaksir respon secara titik & interval dengan pendekatan matriks"),
    B("Membentuk model dari data dan menginterpretasikannya"),
    SPACER(),
    H("Alur Bahasan"),
    B("Konsep regresi vs korelasi  →  Model & asumsi  →  Turunan OLS (skalar)"),
    B("Notasi matriks  →  Turunan OLS (matriks)  →  Sifat estimator (BLUE)"),
    B("Prediksi & interval  →  Dekomposisi ANOVA & R²  →  Praktik Python"),
])

# ================= SECTION 1 =================
d.section("1", "Konsep Dasar: Regresi vs Korelasi")

d.content("Regresi vs Korelasi", [
    H("Analisis Korelasi"),
    B("Mengukur KEKUATAN & ARAH hubungan linier antara dua variabel"),
    M("r = Σ(xᵢ−x̄)(yᵢ−ȳ) / √[ Σ(xᵢ−x̄)² · Σ(yᵢ−ȳ)² ]"),
    B("Simetris (X ↔ Y setara), tidak berdimensi, −1 ≤ r ≤ 1"),
    SPACER(),
    H("Analisis Regresi"),
    B("Memodelkan hubungan FUNGSIONAL: Y = f(X) + galat"),
    B("Asimetris: X = prediktor (penyebab), Y = respon (akibat)"),
    B("Tujuan: estimasi pengaruh, prediksi, dan pengambilan keputusan"),
], subtitle="Keduanya mengukur asosiasi linier, tetapi tujuan dan perlakuan variabelnya berbeda")

# ================= SECTION 2 =================
d.section("2", "Model & Asumsi")

d.content("Model Regresi Linier Sederhana (RLS)", [
    H("Bentuk Model (untuk 1 prediktor)"),
    M("Yᵢ = β₀ + β₁Xᵢ + εᵢ ,   i = 1, 2, …, n", sz=22),
    SPACER(),
    H("Komponen"),
    B("Yᵢ  : nilai variabel respon pengamatan ke-i"),
    B("Xᵢ  : nilai variabel prediktor pengamatan ke-i"),
    B("β₀  : intercept — nilai harapan Y saat X = 0"),
    B("β₁  : slope — perubahan rata-rata Y per satu satuan kenaikan X"),
    B("εᵢ  : galat/error acak yang tidak terjelaskan model"),
    NOTE("β₀ dan β₁ adalah PARAMETER populasi yang nilainya tidak diketahui → ditaksir dari data menjadi β̂₀ dan β̂₁"),
])

d.boxed("Asumsi Klasik Regresi (Gauss-Markov + Normal)", [
    H("Empat Asumsi pada Galat εᵢ"),
    B("1. Nilai harapan nol:  E(εᵢ) = 0"),
    B("2. Homoskedastisitas (Identik):  Var(εᵢ) = σ²  konstan untuk semua i"),
    B("3. Independen:  Cov(εᵢ, εⱼ) = 0  untuk i ≠ j (tidak ada autokorelasi)"),
    B("4. Normalitas:  εᵢ ~ N(0, σ²)  — diperlukan untuk uji hipotesis"),
], box_title="Ringkasan (notasi IIDN):",
   box_paras=[M("εᵢ ~ IIDN(0, σ²)   →   Identik, Independen, Distribusi Normal", sz=18),
              P("Asumsi 1–3 dibutuhkan agar OLS bersifat BLUE; asumsi 4 dibutuhkan untuk uji-t & uji-F.", sz=13, i=True, algn="ctr")])

# ================= SECTION 3 =================
d.section("3", "Turunan OLS (Pendekatan Skalar)")

d.content("Prinsip Ordinary Least Squares (OLS)", [
    H("Ide Dasar"),
    B("Pilih β̂₀, β̂₁ yang MEMINIMUMKAN jumlah kuadrat galat (residual)"),
    M("Q(β₀,β₁) = Σᵢ εᵢ² = Σᵢ (Yᵢ − β₀ − β₁Xᵢ)²", sz=21),
    SPACER(),
    H("Mengapa dikuadratkan?"),
    B("Agar galat positif & negatif tidak saling meniadakan"),
    B("Memberi penalti lebih besar pada galat besar"),
    B("Fungsi Q berbentuk paraboloid (cembung) → minimum global dijamin ada"),
    NOTE("Minimum diperoleh dengan menurunkan Q terhadap β₀ dan β₁, lalu menyamakan dengan nol (syarat perlu / first-order condition)."),
])

d.content("Turunan Parsial terhadap β₀", [
    H("Langkah demi Langkah"),
    STEP(1, "Tuliskan fungsi objektif:"),
    M("Q = Σ (Yᵢ − β₀ − β₁Xᵢ)²"),
    STEP(2, "Turunkan terhadap β₀ memakai aturan rantai. Turunan bagian dalam (Yᵢ−β₀−β₁Xᵢ) terhadap β₀ adalah (−1):"),
    M("∂Q/∂β₀ = Σ 2(Yᵢ − β₀ − β₁Xᵢ)·(−1) = −2 Σ (Yᵢ − β₀ − β₁Xᵢ)"),
    STEP(3, "Samakan dengan nol dan bagi −2:"),
    M("Σ (Yᵢ − β̂₀ − β̂₁Xᵢ) = 0"),
    STEP(4, "Uraikan sigma → diperoleh Persamaan Normal (1):"),
    M("Σ Yᵢ = n·β̂₀ + β̂₁ Σ Xᵢ      …(Persamaan Normal 1)", sz=18),
])

d.content("Turunan Parsial terhadap β₁", [
    STEP(1, "Turunkan Q terhadap β₁. Turunan bagian dalam terhadap β₁ adalah (−Xᵢ):"),
    M("∂Q/∂β₁ = Σ 2(Yᵢ − β₀ − β₁Xᵢ)·(−Xᵢ) = −2 Σ Xᵢ(Yᵢ − β₀ − β₁Xᵢ)"),
    STEP(2, "Samakan dengan nol dan bagi −2:"),
    M("Σ Xᵢ(Yᵢ − β̂₀ − β̂₁Xᵢ) = 0"),
    STEP(3, "Uraikan → Persamaan Normal (2):"),
    M("Σ XᵢYᵢ = β̂₀ Σ Xᵢ + β̂₁ Σ Xᵢ²      …(Persamaan Normal 2)", sz=18),
    SPACER(),
    NOTE("Dua persamaan normal, dua variabel yang tidak diketahui (β̂₀, β̂₁) → sistem linier yang dapat diselesaikan."),
])

d.content("Menyelesaikan Persamaan Normal → Rumus β̂₁, β̂₀", [
    STEP(1, "Dari Persamaan Normal (1), bagi n:  ȳ = β̂₀ + β̂₁x̄  →  β̂₀ = ȳ − β̂₁x̄"),
    STEP(2, "Substitusikan β̂₀ ke Persamaan Normal (2), lalu kelompokkan suku β̂₁:"),
    M("Σ XᵢYᵢ = (ȳ − β̂₁x̄)Σ Xᵢ + β̂₁ Σ Xᵢ²"),
    M("Σ XᵢYᵢ − ȳ Σ Xᵢ = β̂₁ ( Σ Xᵢ² − x̄ Σ Xᵢ )"),
    STEP(3, "Gunakan identitas: ΣXᵢYᵢ − nx̄ȳ = Sₓᵧ dan ΣXᵢ² − nx̄² = Sₓₓ. Diperoleh:"),
    M("β̂₁ = Sₓᵧ / Sₓₓ = Σ(Xᵢ−x̄)(Yᵢ−ȳ) / Σ(Xᵢ−x̄)²", sz=20, color=REDC),
    M("β̂₀ = ȳ − β̂₁ x̄", sz=20, color=REDC),
    NOTE("β̂₁ = Sₓᵧ/Sₓₓ. Perhatikan hubungan dengan korelasi: β̂₁ = r · (sᵧ/sₓ)."),
])

# ================= SECTION 4 =================
d.section("4", "Regresi Berganda & Pendekatan Matriks")

d.content("Model Regresi Linier Berganda (RLB)", [
    H("Bentuk Model (p prediktor)"),
    M("Yᵢ = β₀ + β₁Xᵢ₁ + β₂Xᵢ₂ + … + βₚXᵢₚ + εᵢ", sz=20),
    SPACER(),
    H("Interpretasi Koefisien βⱼ"),
    B("βⱼ = perubahan rata-rata Y bila Xⱼ naik 1 satuan, DENGAN prediktor lain DITAHAN tetap (ceteris paribus)"),
    B("Disebut juga 'partial regression coefficient'"),
    SPACER(),
    H("Struktur Data"),
    MONO("Obs |  Y  |  X1   X2  ... Xp"),
    MONO(" 1  |  Y1 |  X11  X12 ... X1p"),
    MONO(" 2  |  Y2 |  X21  X22 ... X2p"),
    MONO(" .  |  .  |   .    .   .   ."),
    MONO(" n  |  Yn |  Xn1  Xn2 ... Xnp"),
])

d.content("Penulisan dalam Notasi Matriks", [
    H("Model ringkas:"),
    M("Y = Xβ + ε", sz=26, color=REDC),
    SPACER(),
    H("Definisi tiap matriks/vektor:"),
    MONO("     [ Y1 ]        [ 1  X11  X12 ... X1p ]"),
    MONO(" Y = [ Y2 ]    X =  [ 1  X21  X22 ... X2p ]"),
    MONO("     [ .. ]        [ .   .    .   .    .  ]"),
    MONO("     [ Yn ]        [ 1  Xn1  Xn2 ... Xnp ]"),
    MONO("   (n x 1)              ( n x (p+1) )"),
    SPACER(4),
    MONO(" β = [β0 β1 ... βp]'   (p+1 x 1)      ε = [ε1 ... εn]'  (n x 1)"),
    NOTE("Kolom pertama matriks X berisi angka 1 semua — inilah yang menghasilkan intercept β₀."),
])

d.content("Fungsi Objektif dalam Bentuk Matriks", [
    H("Jumlah kuadrat galat (SSE) sebagai perkalian matriks"),
    M("Q(β) = ε'ε = (Y − Xβ)'(Y − Xβ)", sz=21),
    STEP(1, "Uraikan perkalian (ingat (Xβ)' = β'X'):"),
    M("Q = Y'Y − β'X'Y − Y'Xβ + β'X'Xβ"),
    STEP(2, "Karena Y'Xβ adalah skalar (1x1), maka Y'Xβ = (Y'Xβ)' = β'X'Y. Kedua suku tengah digabung:"),
    M("Q = Y'Y − 2β'X'Y + β'X'Xβ", sz=20),
    NOTE("Bentuk ini adalah fungsi kuadratik terhadap vektor β. Selanjutnya diturunkan memakai kalkulus matriks."),
])

d.content("Aturan Turunan Matriks yang Dipakai", [
    H("Dua identitas turunan vektor (a = konstanta, A = matriks simetris)"),
    M("∂(β'a)/∂β = a", sz=20),
    M("∂(β'Aβ)/∂β = 2Aβ    (bila A simetris)", sz=20),
    SPACER(),
    H("Terapkan pada Q = Y'Y − 2β'(X'Y) + β'(X'X)β"),
    B("Suku Y'Y konstan terhadap β → turunannya 0"),
    B("Suku −2β'(X'Y): bentuk β'a dengan a = X'Y → turunan = −2X'Y"),
    B("Suku β'(X'X)β: bentuk β'Aβ dengan A = X'X (simetris) → turunan = 2X'Xβ"),
    NOTE("X'X selalu simetris karena (X'X)' = X'(X')' = X'X."),
])

d.content("Turunan = 0 → Persamaan Normal & Estimator OLS", [
    STEP(1, "Jumlahkan hasil turunan tiap suku dan samakan dengan vektor nol:"),
    M("∂Q/∂β = −2X'Y + 2X'Xβ = 0"),
    STEP(2, "Pindahkan ruas & bagi 2 → Persamaan Normal (bentuk matriks):"),
    M("X'X β̂ = X'Y", sz=22, color=NAVY),
    STEP(3, "Bila X'X non-singular (dapat diinverskan), kalikan kedua ruas dengan (X'X)⁻¹ dari kiri:"),
    M("β̂ = (X'X)⁻¹ X'Y", sz=26, color=REDC),
    NOTE("Inilah rumus utama OLS. Syarat: kolom-kolom X saling bebas linier (tidak ada multikolinearitas sempurna) agar (X'X)⁻¹ ada."),
])

d.content("Prosedur Perhitungan β̂ (langkah numerik)", [
    STEP(1, "Bentuk X (tambahkan kolom 1) dan vektor Y"),
    STEP(2, "Hitung X'X  → matriks simetris berukuran (p+1)×(p+1)"),
    STEP(3, "Hitung X'Y  → vektor berukuran (p+1)×1"),
    STEP(4, "Hitung invers (X'X)⁻¹  (adjoint / Gauss-Jordan)"),
    STEP(5, "Kalikan:  β̂ = (X'X)⁻¹ · X'Y"),
    SPACER(),
    H("Contoh struktur untuk 2 prediktor (p = 2)"),
    MONO("        [  n      ΣX1     ΣX2   ]         [ ΣY    ]"),
    MONO(" X'X =  [ ΣX1    ΣX1²   ΣX1X2  ]   X'Y =  [ ΣX1Y  ]"),
    MONO("        [ ΣX2   ΣX1X2   ΣX2²   ]         [ ΣX2Y  ]"),
])

# ================= SECTION 5 =================
d.section("5", "Sifat Estimator & Inferensi")

d.boxed("Sifat Estimator OLS: Teorema Gauss-Markov", [
    H("Di bawah asumsi 1–3, OLS adalah BLUE"),
    B("Best      : variansi terkecil di antara semua estimator linier tak bias"),
    B("Linear    : β̂ merupakan fungsi linier dari Y  (β̂ = [(X'X)⁻¹X'] Y)"),
    B("Unbiased  : E(β̂) = β  (tak bias)"),
    B("Estimator"),
    SPACER(),
    H("Bukti ketakbiasan (ringkas)"),
    M("E(β̂) = E[(X'X)⁻¹X'Y] = (X'X)⁻¹X' E(Xβ+ε) = (X'X)⁻¹X'Xβ = β", sz=15),
], box_title="Matriks Variansi-Kovariansi:",
   box_paras=[M("Var(β̂) = σ²(X'X)⁻¹      ;      σ̂² = MSE = SSE/(n−p−1)", sz=18),
              P("Akar diagonal matriks ini memberi standard error tiap koefisien: SE(β̂ⱼ) = √(MSE·cⱼⱼ).", sz=13, i=True, algn="ctr")])

d.content("Prediksi Respon: Titik & Interval", [
    H("Nilai prediksi (fitted values)"),
    M("Ŷ = Xβ̂ = X(X'X)⁻¹X'Y = HY   ;   H = X(X'X)⁻¹X'  (Hat Matrix)"),
    B("H simetris (H'=H) dan idempoten (HH=H); trace(H) = p+1"),
    SPACER(),
    H("Prediksi untuk titik baru x₀ = (1, x₀₁, …, x₀ₚ)'"),
    M("Ŷ₀ = x₀' β̂"),
    SPACER(),
    H("Interval Kepercayaan rata-rata respon E(Y|x₀)"),
    M("Ŷ₀ ± t(α/2, n−p−1) · √[ MSE · x₀'(X'X)⁻¹x₀ ]", sz=17),
    H("Interval Prediksi observasi individu baru"),
    M("Ŷ₀ ± t(α/2, n−p−1) · √[ MSE · (1 + x₀'(X'X)⁻¹x₀) ]", sz=17),
    NOTE("Interval prediksi SELALU lebih lebar dari interval kepercayaan karena ada tambahan variabilitas individu (angka 1 di dalam akar)."),
])

d.content("Dekomposisi Variasi & Koefisien Determinasi", [
    H("Identitas Jumlah Kuadrat"),
    M("SST = SSR + SSE", sz=22, color=NAVY),
    ML("SST = Σ(Yᵢ−ȳ)² = Y'Y − nȳ²      (total)"),
    ML("SSR = Σ(Ŷᵢ−ȳ)² = β̂'X'Y − nȳ²    (regresi/terjelaskan)"),
    ML("SSE = Σ(Yᵢ−Ŷᵢ)² = Y'Y − β̂'X'Y    (error/sisa)"),
    SPACER(),
    H("Koefisien Determinasi"),
    M("R² = SSR/SST = 1 − SSE/SST     (0 ≤ R² ≤ 1)", sz=19, color=REDC),
    M("R²adj = 1 − [SSE/(n−p−1)] / [SST/(n−1)]", sz=18),
    NOTE("R²adj memberi penalti saat menambah prediktor yang tidak berguna, sehingga lebih adil untuk membandingkan model dengan jumlah prediktor berbeda."),
])

# ================= SECTION 6 : Contoh numerik =================
d.section("6", "Contoh Numerik (Manual)")

d.content("Contoh: 2 Prediktor, 5 Pengamatan", [
    H("Data"),
    MONO(" i |  Y  | X1 | X2"),
    MONO(" 1 | 10  |  2 |  1"),
    MONO(" 2 | 15  |  3 |  2"),
    MONO(" 3 | 18  |  4 |  3"),
    MONO(" 4 | 22  |  5 |  2"),
    MONO(" 5 | 25  |  6 |  4"),
    SPACER(),
    H("Hasil perkalian matriks"),
    MONO("        [  5   20   12 ]          [  90 ]"),
    MONO(" X'X =  [ 20   90   52 ]   X'Y =  [ 393 ]"),
    MONO("        [ 12   52   34 ]          [ 227 ]"),
    NOTE("Langkah berikutnya: hitung (X'X)⁻¹ lalu β̂ = (X'X)⁻¹X'Y. Di sesi praktik, ini diselesaikan dengan NumPy."),
])

# ================= SECTION 7 : Python =================
d.section("7", "Praktik Python")

d.code("Praktik 1 — OLS Manual dengan NumPy",
    [P("Menghitung β̂ = (X'X)⁻¹X'Y secara langsung dari rumus matriks.", sz=15)],
    [
        "import numpy as np",
        "",
        "# Data contoh (2 prediktor)",
        "Y  = np.array([10, 15, 18, 22, 25], dtype=float)",
        "X1 = np.array([2, 3, 4, 5, 6], dtype=float)",
        "X2 = np.array([1, 2, 3, 2, 4], dtype=float)",
        "",
        "# Matriks desain X: kolom 1 (intercept) + prediktor",
        "n = len(Y)",
        "X = np.column_stack([np.ones(n), X1, X2])",
        "",
        "# Rumus OLS: beta = (X'X)^(-1) X'Y",
        "XtX = X.T @ X",
        "XtY = X.T @ Y",
        "beta = np.linalg.inv(XtX) @ XtY",
        "print('beta0, beta1, beta2 =', beta)",
        "",
        "# Prediksi & residual",
        "Y_hat = X @ beta",
        "resid = Y - Y_hat",
    ],
    [NOTE("Gunakan np.linalg.solve(XtX, XtY) yang lebih stabil numerik dibanding inv() secara eksplisit.")])

d.code("Praktik 2 — Regresi dengan statsmodels (lengkap uji)",
    [P("statsmodels memberi ringkasan lengkap: koefisien, SE, t, p-value, R².", sz=15)],
    [
        "import statsmodels.api as sm",
        "import pandas as pd",
        "",
        "df = pd.DataFrame({'Y':[10,15,18,22,25],",
        "                   'X1':[2,3,4,5,6],",
        "                   'X2':[1,2,3,2,4]})",
        "",
        "X = sm.add_constant(df[['X1','X2']])   # tambah kolom intercept",
        "model = sm.OLS(df['Y'], X).fit()",
        "",
        "print(model.summary())     # tabel lengkap",
        "print(model.params)        # koefisien beta_hat",
        "print(model.rsquared)      # R-squared",
        "print(model.conf_int())    # interval kepercayaan koefisien",
    ],
    [NOTE("model.predict(X_baru) untuk prediksi; model.get_prediction(X_baru).summary_frame() untuk interval kepercayaan & prediksi.")])

d.code("Praktik 3 — Visualisasi Garis Regresi",
    [P("Scatter plot data + garis regresi untuk kasus satu prediktor.", sz=15)],
    [
        "import numpy as np, matplotlib.pyplot as plt",
        "import statsmodels.api as sm",
        "",
        "X1 = np.array([2,3,4,5,6], dtype=float)",
        "Y  = np.array([10,15,18,22,25], dtype=float)",
        "",
        "model = sm.OLS(Y, sm.add_constant(X1)).fit()",
        "xs = np.linspace(X1.min(), X1.max(), 100)",
        "ys = model.predict(sm.add_constant(xs))",
        "",
        "plt.scatter(X1, Y, label='Data')             # titik data",
        "plt.plot(xs, ys, 'r-', label='Garis regresi') # garis Y_hat",
        "plt.xlabel('X1'); plt.ylabel('Y'); plt.legend()",
        "plt.title('Regresi Linier Sederhana')",
        "plt.show()",
    ],
    [NOTE("Titik-titik = data aktual; garis merah = Ŷ. Jarak vertikal titik ke garis = residual eᵢ.")])

# ---- Visualisasi konsep ----
d.content("Ilustrasi Konsep: Residual pada Scatter Plot", [
    H("Yang tergambar pada grafik regresi"),
    MONO(" Y"),
    MONO(" |            . (Yi)"),
    MONO(" |           /|"),
    MONO(" |          / | eᵢ = Yi − Ŷi  (residual = garis putus-putus)"),
    MONO(" |     ___ /  o (Ŷi di garis)"),
    MONO(" | ___/   garis Ŷ = β̂0 + β̂1 X"),
    MONO(" |/______________________ X"),
    SPACER(),
    B("Titik (o) pada garis = nilai prediksi Ŷᵢ"),
    B("Titik (.) = data aktual Yᵢ"),
    B("OLS meminimumkan TOTAL Σeᵢ² = jumlah kuadrat semua jarak vertikal ini"),
])

# ---- Ringkasan ----
d.boxed("Ringkasan Rumus Kunci Minggu 1", [
    M("β̂ = (X'X)⁻¹X'Y            (Estimator OLS)", sz=16),
    M("Ŷ = Xβ̂ = HY ,  H = X(X'X)⁻¹X'   (Hat Matrix)", sz=16),
    M("SSE = Y'Y − β̂'X'Y  ;  MSE = SSE/(n−p−1)", sz=16),
    M("Var(β̂) = σ²(X'X)⁻¹  ;  SE(β̂ⱼ) = √(MSE·cⱼⱼ)", sz=16),
    M("R² = 1 − SSE/SST", sz=16),
], box_title="Kaitan antar konsep:",
   box_paras=[P("Turunan parsial Q → persamaan normal → β̂ → Ŷ, residual → SSE, MSE → SE, uji-t, R². Semua bermuara dari satu prinsip: minimalkan jumlah kuadrat galat.", sz=14, algn="ctr")])

d.title_slide(["TERIMA KASIH", "Lanjut ke Minggu 2: Pengujian Parameter"],
              ["Latihan: buktikan E(β̂)=β dan SST=SSR+SSE dengan notasi matriks",
               "Kerjakan Praktik Python 1–3 dan bandingkan hasil manual vs statsmodels"])

d.save("/projects/sandbox/Materi_Pemodelan_Statistika/PPT_Minggu_01_Regresi_Linier.pptx")
print("Week 1 done:", len(d.slides), "slides")
