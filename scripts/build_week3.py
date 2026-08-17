# -*- coding: utf-8 -*-
"""Week 3: Multikolinearitas - detailed derivations."""
from pptx_engine import *

d = Deck(footer="Pemodelan Statistika (SD234306)  |  Minggu 3 - Multikolinearitas  |  ITS Sains Data")

d.title_slide(
    ["MINGGU 3", "Multikolinearitas"],
    ["Pemodelan Statistika (SD234306)", "Program Studi Sains Data - ITS",
     "Deteksi (VIF, Eigenvalue) - Konsekuensi - Ridge & PCR - Praktik Python"])

d.content("Peta Materi Pertemuan 3", [
    H("Sub-CPMK"),
    B("Menjelaskan pengertian multikolinearitas"),
    B("Mendeteksi adanya multikolinearitas"),
    B("Menjelaskan konsekuensi jika terdapat multikolinearitas"),
    B("Mengatasi bila terjadi multikolinearitas"),
    SPACER(),
    H("Alur Bahasan"),
    B("Pengertian & penyebab  →  Konsekuensi (turunan variansi)"),
    B("Deteksi: korelasi, VIF (turunan), tolerance, eigenvalue, condition number"),
    B("Solusi: eliminasi, Ridge (turunan), LASSO, PCR  →  Python"),
])

# ============ SECTION 1 ============
d.section("1", "Pengertian & Penyebab")

d.content("Apa itu Multikolinearitas?", [
    H("Definisi"),
    B("Terdapat hubungan linier (korelasi tinggi) antara dua atau lebih variabel prediktor"),
    M("c₁X₁ + c₂X₂ + … + cₚXₚ ≈ 0   (ada kombinasi linier ≈ nol)", sz=17),
    SPACER(),
    H("Dua tingkatan"),
    B("Sempurna (perfect): hubungan eksak → X'X SINGULAR → (X'X)⁻¹ tidak ada → OLS gagal"),
    B("Mendekati sempurna (near): hubungan sangat kuat → det(X'X) ≈ 0 → (X'X)⁻¹ tidak stabil"),
    SPACER(),
    H("Penyebab"),
    B("Variabel alamiah berkorelasi; variabel lag; suku polinomial (X, X², X³)"),
    B("Sampel terbatas; terlalu banyak prediktor redundan"),
])

# ============ SECTION 2 ============
d.section("2", "Konsekuensi")

d.content("Turunan: Mengapa Variansi Membesar", [
    STEP(1, "Variansi koefisien ke-j (hasil Minggu 2):"),
    M("Var(β̂ⱼ) = σ² · cⱼⱼ ,  cⱼⱼ = [(X'X)⁻¹]ⱼⱼ"),
    STEP(2, "Dapat ditunjukkan cⱼⱼ berkaitan dengan Rⱼ² (R² regresi Xⱼ atas prediktor lain):"),
    M("Var(β̂ⱼ) = σ² / [ (1 − Rⱼ²) · Σᵢ(Xᵢⱼ − X̄ⱼ)² ]", sz=18, color=REDC),
    STEP(3, "Amati faktor (1 − Rⱼ²) pada penyebut:"),
    B("Jika Xⱼ hampir kombinasi linier prediktor lain → Rⱼ² → 1"),
    B("Maka (1 − Rⱼ²) → 0  →  Var(β̂ⱼ) → ∞"),
    NOTE("Inilah inti masalah: multikolinearitas 'meniup' variansi estimator sehingga koefisien menjadi sangat tidak presisi."),
])

d.boxed("Konsekuensi Praktis", [
    B("1. Variansi & standard error MEMBESAR → estimasi tidak presisi"),
    B("2. Interval kepercayaan SANGAT LEBAR"),
    B("3. Uji-t cenderung TIDAK signifikan (t = β̂ⱼ/SE kecil karena SE besar)"),
    B("4. Tanda koefisien bisa berlawanan dengan teori (tidak stabil)"),
], box_title="Gejala klasik (mudah dikenali):",
   box_paras=[P("Uji F SIGNIFIKAN (model bagus keseluruhan), tetapi SEMUA uji-t TIDAK signifikan. R² tinggi namun koefisien individual tidak dapat diinterpretasi.", sz=14, algn="ctr")])

d.content("Yang TIDAK Terpengaruh", [
    H("Multikolinearitas tidak merusak semuanya"),
    B("β̂ tetap BLUE — Teorema Gauss-Markov masih berlaku"),
    B("Kemampuan PREDIKSI tetap baik (bila pola korelasi sama di data baru)"),
    B("R² dan uji F keseluruhan tetap valid"),
    SPACER(),
    NOTE("Masalah utamanya adalah INTERPRETASI pengaruh masing-masing prediktor, bukan prediksi. Jika tujuan hanya prediksi, multikolinearitas sering bisa ditoleransi."),
])

# ============ SECTION 3 ============
d.section("3", "Metode Deteksi")

d.content("1) Matriks Korelasi Antar Prediktor", [
    M("rⱼₖ = Σ(Xᵢⱼ−X̄ⱼ)(Xᵢₖ−X̄ₖ) / √[Σ(Xᵢⱼ−X̄ⱼ)²·Σ(Xᵢₖ−X̄ₖ)²]", sz=15),
    SPACER(),
    B("Indikasi multikolinearitas bila |rⱼₖ| > 0.8 atau 0.9"),
    SPACER(),
    H("Keterbatasan"),
    B("Hanya mendeteksi kolinearitas PAIRWISE (antar dua variabel)"),
    B("Tidak dapat mendeteksi kolinearitas yang melibatkan >2 variabel sekaligus"),
    NOTE("Karena itu perlu ukuran yang melibatkan seluruh prediktor sekaligus, yaitu VIF."),
])

d.content("2) VIF — Turunan & Makna", [
    STEP(1, "Bandingkan variansi aktual dengan variansi 'ideal' (bila Xⱼ ortogonal, Rⱼ²=0):"),
    M("Var(β̂ⱼ) = [ σ² / Σ(Xᵢⱼ−X̄ⱼ)² ] × 1/(1−Rⱼ²)"),
    STEP(2, "Faktor pengali variansi akibat korelasi disebut VIF:"),
    M("VIFⱼ = 1 / (1 − Rⱼ²)", sz=22, color=REDC),
    B("Rⱼ² : R² dari regresi Xⱼ terhadap SEMUA prediktor lain"),
    SPACER(),
    H("Aturan interpretasi"),
    B("VIF = 1  : tidak ada korelasi dengan prediktor lain"),
    B("VIF > 5  : multikolinearitas moderat"),
    B("VIF > 10 : multikolinearitas serius"),
])

d.content("3) Tolerance, Eigenvalue & Condition Number", [
    H("Tolerance"),
    M("TOLⱼ = 1/VIFⱼ = 1 − Rⱼ² ;  TOL < 0.1 → serius"),
    SPACER(),
    H("Eigenvalue & Condition Number"),
    B("Dekomposisi X'X: eigenvalue λ₁ ≥ λ₂ ≥ … ≥ λₚ"),
    M("κ = √(λmax / λmin)", sz=20, color=REDC),
    MONO("κ < 10        : tidak ada masalah"),
    MONO("10 <= κ < 30  : moderat"),
    MONO("κ >= 30       : serius"),
    B("λₖ ≈ 0 → det(X'X) = Πλₖ ≈ 0 → matriks mendekati singular"),
])

d.content("4) Variance Decomposition Proportions", [
    H("Dekomposisi variansi tiap β̂ⱼ menurut eigenvalue"),
    M("Var(β̂ⱼ) = σ² · Σₖ [ pⱼₖ² / λₖ ]", sz=18),
    B("pⱼₖ = elemen eigenvector; suku dengan λₖ kecil mendominasi variansi"),
    M("Proporsi: πⱼₖ = (pⱼₖ²/λₖ) / Σₘ(pⱼₘ²/λₘ)", sz=16),
    SPACER(),
    H("Aturan (Belsley-Kuh-Welsch)"),
    B("Jika suatu eigenvalue kecil (condition index besar) menyumbang proporsi variansi > 0.5 untuk DUA atau lebih koefisien → variabel-variabel itu terlibat multikolinearitas"),
])

# ============ SECTION 4 ============
d.section("4", "Metode Penyelesaian")

d.content("A) Eliminasi Variabel", [
    H("Prinsip"),
    B("Hapus salah satu variabel yang berkorelasi tinggi"),
    SPACER(),
    H("Kriteria pemilihan variabel yang dibuang"),
    B("Variabel dengan VIF tertinggi"),
    B("Variabel yang secara substantif kurang penting"),
    B("Gunakan seleksi otomatis: Forward, Backward, Stepwise"),
    SPACER(),
    B("Kelebihan: sederhana, model mudah diinterpretasi"),
    B("Kekurangan: kehilangan informasi, risiko omitted variable bias"),
])

d.content("B) Ridge Regression — Turunan", [
    STEP(1, "Tambahkan penalti L2 (mengecilkan koefisien) pada fungsi objektif:"),
    M("Q(β) = (Y−Xβ)'(Y−Xβ) + k·β'β ,  k > 0"),
    STEP(2, "Turunkan terhadap β dan samakan nol:"),
    M("∂Q/∂β = −2X'Y + 2X'Xβ + 2kβ = 0"),
    STEP(3, "Kelompokkan β (gunakan Iβ = β):"),
    M("(X'X + kI) β = X'Y"),
    STEP(4, "Selesaikan:"),
    M("β̂(ridge) = (X'X + kI)⁻¹ X'Y", sz=22, color=REDC),
    NOTE("Menambahkan k pada diagonal membuat (X'X + kI) selalu dapat diinverskan, walaupun X'X hampir singular."),
])

d.content("Ridge: Trade-off Bias vs Variansi", [
    H("Sifat estimator ridge"),
    B("BIAS: E(β̂ridge) ≠ β (bukan estimator tak bias)"),
    B("Variansi LEBIH KECIL dari OLS"),
    M("MSE(β̂ridge) = Variansi + (Bias)²", sz=18),
    B("Untuk k tepat: MSE(ridge) < MSE(OLS) → walau bias, lebih akurat total"),
    SPACER(),
    H("Memilih konstanta k"),
    B("Ridge Trace: plot β̂ⱼ(k) vs k; pilih k terkecil saat koefisien mulai stabil"),
    B("Hoerl-Kennard: k = p·MSE / (β̂'β̂)"),
    B("Cross-validation: pilih k yang meminimumkan galat prediksi"),
])

d.content("Ridge — Contoh Numerik (data standar)", [
    H("Matriks korelasi & vektor korelasi respon"),
    MONO(" R = [ 1.0  0.9 ]     r = [ 0.8 ]"),
    MONO("     [ 0.9  1.0 ]         [ 0.7 ]"),
    ML("OLS: β̂* = R⁻¹r = (0.89, −0.11)  ← β₂ negatif (tak logis!)"),
    SPACER(),
    H("Ridge k = 0.1"),
    M("β̂*(ridge) = (R + 0.1I)⁻¹ r = (0.625, 0.125)", sz=17, color=REDC),
    B("Tanda β₂ kembali positif (sesuai korelasi 0.7) & lebih stabil"),
    MONO("Ridge Trace:  k=0  →(0.89, −0.11)"),
    MONO("              k=0.1→(0.625, 0.125)"),
    MONO("              k=0.3→(0.466, 0.216)"),
])

d.content("C) LASSO & Principal Component Regression", [
    H("LASSO (penalti L1)"),
    M("min Σ(Yᵢ−xᵢ'β)² + λ Σ|βⱼ|", sz=18),
    B("Melakukan shrinkage DAN seleksi variabel (sebagian β̂ⱼ menjadi tepat 0)"),
    SPACER(),
    H("Principal Component Regression (PCR)"),
    B("1. Standardisasi prediktor → hitung matriks korelasi R"),
    B("2. Dekomposisi eigen: R = PΛP'"),
    B("3. Bentuk komponen utama Z = X*P (saling ortogonal)"),
    B("4. Buang komponen dengan λ kecil, regresikan Y atas komponen tersisa"),
    B("Kelebihan: hilangkan multikolinearitas total; Kekurangan: interpretasi sulit"),
])

d.boxed("Perbandingan Metode Penyelesaian", [
    MONO("Metode      | Kelebihan             | Kekurangan"),
    MONO("------------+-----------------------+---------------------"),
    MONO("Eliminasi   | sederhana             | omitted-variable bias"),
    MONO("Ridge       | stabil, MSE kecil     | bias, pilih k"),
    MONO("LASSO       | shrink + seleksi      | bias koef besar"),
    MONO("PCR         | ortogonal sempurna    | interpretasi sulit"),
], box_title="Pemilihan:",
   box_paras=[P("Jika tujuan interpretasi & ada variabel jelas redundan → eliminasi. Jika semua variabel penting → Ridge/PCR. Jika perlu seleksi otomatis → LASSO.", sz=14, algn="ctr")])

# ============ SECTION 5 ============
d.section("5", "Praktik Python")

d.code("Praktik 1 — Menghitung VIF",
    [P("VIF dihitung dari R² regresi tiap prediktor terhadap prediktor lain.", sz=15)],
    [
        "import pandas as pd",
        "from statsmodels.stats.outliers_influence import variance_inflation_factor",
        "from statsmodels.tools.tools import add_constant",
        "",
        "df = pd.DataFrame({'X1':[...], 'X2':[...], 'X3':[...]})",
        "X = add_constant(df)      # sertakan intercept",
        "",
        "vif = pd.DataFrame()",
        "vif['fitur'] = X.columns",
        "vif['VIF'] = [variance_inflation_factor(X.values, i)",
        "              for i in range(X.shape[1])]",
        "print(vif)",
        "# VIF > 10 -> multikolinearitas serius",
    ],
    [NOTE("Abaikan baris 'const'; fokus pada VIF prediktor. VIFⱼ = 1/(1−Rⱼ²).")])

d.code("Praktik 2 — Eigenvalue & Condition Number",
    [P("Diagnosa multikolinearitas melalui struktur eigen matriks korelasi.", sz=15)],
    [
        "import numpy as np",
        "",
        "R = np.corrcoef(df.values, rowvar=False)   # matriks korelasi",
        "eigvals = np.linalg.eigvalsh(R)",
        "eigvals = np.sort(eigvals)[::-1]",
        "",
        "cond_number = np.sqrt(eigvals.max() / eigvals.min())",
        "print('Eigenvalues :', eigvals)",
        "print('Condition No:', cond_number)",
        "# CN >= 30 -> multikolinearitas serius",
    ],
    [NOTE("np.linalg.cond(X) juga memberi condition number matriks desain X secara langsung.")])

d.code("Praktik 3 — Ridge Regression & Ridge Trace",
    [P("Bandingkan koefisien OLS vs Ridge dan gambar Ridge Trace.", sz=15)],
    [
        "import numpy as np, matplotlib.pyplot as plt",
        "from sklearn.linear_model import Ridge, RidgeCV",
        "from sklearn.preprocessing import StandardScaler",
        "",
        "Xs = StandardScaler().fit_transform(X_raw)   # standardisasi",
        "",
        "# Ridge Trace: koefisien vs k (alpha)",
        "alphas = np.logspace(-3, 2, 50)",
        "coefs = [Ridge(alpha=a).fit(Xs, y).coef_ for a in alphas]",
        "plt.plot(alphas, coefs); plt.xscale('log')",
        "plt.xlabel('k (alpha)'); plt.ylabel('koefisien'); plt.show()",
        "",
        "# Pilih k optimal via cross-validation",
        "best = RidgeCV(alphas=alphas).fit(Xs, y)",
        "print('k optimal =', best.alpha_)",
    ],
    [NOTE("Pada Ridge Trace, pilih k terkecil di mana koefisien sudah relatif stabil.")])

d.boxed("Ringkasan Rumus Kunci Minggu 3", [
    M("VIFⱼ = 1/(1−Rⱼ²)              (VIF>10 → serius)", sz=16),
    M("Var(β̂ⱼ) = σ²·VIFⱼ / Σ(Xᵢⱼ−X̄ⱼ)²   (efek pada variansi)", sz=15),
    M("κ = √(λmax/λmin)              (CN≥30 → serius)", sz=16),
    M("β̂(ridge) = (X'X + kI)⁻¹X'Y     (Ridge Estimator)", sz=16),
], box_title="Deteksi cepat di lapangan:",
   box_paras=[P("Uji F signifikan tetapi semua uji-t tidak signifikan, disertai VIF > 10 → indikasi kuat multikolinearitas. Atasi dengan eliminasi / Ridge / PCR sesuai tujuan analisis.", sz=14, algn="ctr")])

d.title_slide(["TERIMA KASIH", "Lanjut ke Minggu 4: Regresi Dummy & Nonlinier"],
              ["Latihan: hitung VIF & eigenvalue dari matriks korelasi 3×3",
               "Bandingkan koefisien OLS vs Ridge pada data ber-multikolinearitas"])

d.save("/projects/sandbox/Materi_Pemodelan_Statistika/PPT_Minggu_03_Multikolinearitas.pptx")
print("Week 3 done:", len(d.slides), "slides")
