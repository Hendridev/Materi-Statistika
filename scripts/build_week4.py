# -*- coding: utf-8 -*-
"""Week 4: Regresi Dummy & Nonlinier - detailed derivations."""
from pptx_engine import *

d = Deck(footer="Pemodelan Statistika (SD234306)  |  Minggu 4 - Regresi Dummy & Nonlinier  |  ITS Sains Data")

d.title_slide(
    ["MINGGU 4", "Regresi Variabel Dummy & Regresi Nonlinier"],
    ["Pemodelan Statistika (SD234306)", "Program Studi Sains Data - ITS",
     "Variabel Dummy - Model Interaksi - Gauss-Newton - Praktik Python"])

d.content("Peta Materi Pertemuan 4", [
    H("Sub-CPMK"),
    B("Membuat variabel dummy & pemodelan regresi dummy dengan matriks serta interpretasinya"),
    B("Membedakan regresi non-linier dengan yang dapat dilinierkan (intrinsik)"),
    B("Membuat model non-linier dengan penaksiran parameter secara numerik"),
    SPACER(),
    H("Alur Bahasan"),
    B("BAGIAN A — Dummy: aturan, model ANCOVA, interaksi, matriks, uji"),
    B("BAGIAN B — Nonlinier: linier-dalam-parameter, linierisasi, Gauss-Newton (turunan lengkap)"),
    B("Praktik Python untuk keduanya"),
])

# ================= BAGIAN A =================
d.section("A", "Regresi Variabel Dummy")

d.content("Pengertian & Aturan Variabel Dummy", [
    H("Definisi"),
    B("Variabel buatan bernilai 0/1 untuk memasukkan informasi KUALITATIF (kategorik) ke model regresi"),
    B("Contoh: jenis kelamin, wilayah, pendidikan, musim"),
    SPACER(),
    H("Aturan penting"),
    M("k kategori  →  perlu (k−1) variabel dummy", sz=22, color=REDC),
    B("Satu kategori dijadikan REFERENSI (baseline), semua dummy = 0"),
    NOTE("Bila memakai k dummy (bukan k−1) sekaligus dengan intercept, jumlah dummy = kolom 1 → multikolinearitas SEMPURNA. Inilah 'dummy trap'."),
])

d.content("Contoh Pembentukan Dummy", [
    H("2 kategori (Jenis Kelamin)"),
    M("D₁ = 1 jika Laki-laki ; 0 jika Perempuan (referensi)"),
    SPACER(),
    H("3 kategori (Wilayah A, B, C)"),
    M("D₁ = 1 jika B, 0 lainnya    D₂ = 1 jika C, 0 lainnya"),
    B("Wilayah A = referensi (D₁ = 0, D₂ = 0)"),
    SPACER(),
    H("4 kategori (SMA, S1, S2, S3) → 3 dummy"),
    MONO("Kategori | D1 | D2 | D3"),
    MONO("SMA(ref) |  0 |  0 |  0"),
    MONO("S1       |  1 |  0 |  0"),
    MONO("S2       |  0 |  1 |  0"),
    MONO("S3       |  0 |  0 |  1"),
])

d.content("Model ANCOVA (Dummy + Prediktor Kontinu)", [
    H("Model"),
    M("Y = β₀ + β₁X + β₂D + ε", sz=21),
    SPACER(),
    H("Substitusi nilai D → dua garis"),
    M("D = 0 :  E(Y) = β₀ + β₁X"),
    M("D = 1 :  E(Y) = (β₀ + β₂) + β₁X"),
    SPACER(),
    H("Interpretasi geometris"),
    B("Dua garis SEJAJAR (slope sama = β₁)"),
    B("β₂ = selisih intercept (jarak vertikal antar garis) = differential intercept"),
    NOTE("β₂ mengukur perbedaan rata-rata Y antar kelompok pada nilai X yang sama."),
])

d.content("Model dengan Interaksi (Slope Berbeda)", [
    H("Model"),
    M("Y = β₀ + β₁X + β₂D + β₃(X·D) + ε", sz=20),
    SPACER(),
    H("Substitusi nilai D"),
    M("D = 0 :  E(Y) = β₀ + β₁X            (slope = β₁)"),
    M("D = 1 :  E(Y) = (β₀+β₂) + (β₁+β₃)X   (slope = β₁+β₃)"),
    SPACER(),
    H("Interpretasi"),
    B("β₂ = perbedaan INTERCEPT antar kelompok"),
    B("β₃ = perbedaan SLOPE antar kelompok (efek interaksi)"),
    B("Jika β₃ signifikan → pengaruh X terhadap Y BERBEDA antar kelompok"),
])

d.content("Pendekatan Matriks untuk Model Interaksi", [
    H("Kolom interaksi = perkalian elemen X dan D"),
    MONO("      [ 1  X1  D1  X1*D1 ]"),
    MONO(" X =  [ 1  X2  D2  X2*D2 ]"),
    MONO("      [ .   .   .    .   ]"),
    MONO("      [ 1  Xn  Dn  Xn*Dn ]"),
    SPACER(),
    B("Setelah matriks X terbentuk, estimasi SAMA seperti regresi biasa:"),
    M("β̂ = (X'X)⁻¹X'Y", sz=20, color=REDC),
    NOTE("Variabel dummy & interaksi diperlakukan seperti prediktor biasa dalam matriks desain."),
])

d.content("Contoh Interpretasi: Pendidikan → Gaji", [
    H("Model: Y = β₀ + β₁D₁ + β₂D₂ + β₃D₃  (SMA referensi)"),
    H("Misal hasil estimasi"),
    M("β̂₀=5.5 , β̂₁=3.0 , β̂₂=6.0 , β̂₃=10.0", sz=17),
    SPACER(),
    MONO("SMA : E(Y) = 5.5              = 5.5 juta"),
    MONO("S1  : E(Y) = 5.5 + 3.0        = 8.5 juta"),
    MONO("S2  : E(Y) = 5.5 + 6.0        = 11.5 juta"),
    MONO("S3  : E(Y) = 5.5 + 10.0       = 15.5 juta"),
    NOTE("Setiap koefisien dummy = selisih rata-rata gaji kategori tsb TERHADAP referensi (SMA)."),
])

d.content("Pengujian pada Model Dummy", [
    H("Uji perbedaan intercept"),
    M("H₀: β₂ = 0   →   t = β̂₂/SE(β̂₂)"),
    SPACER(),
    H("Uji perbedaan slope (interaksi)"),
    M("H₀: β₃ = 0   →   t = β̂₃/SE(β̂₃)"),
    SPACER(),
    H("Chow Test (kesamaan dua regresi menyeluruh)"),
    M("H₀: β₂ = β₃ = 0  (dua kelompok identik)", sz=16),
    M("F = [(SSEₚ − SSE₁ − SSE₂)/2] / [(SSE₁+SSE₂)/(n−4)]", sz=15, color=REDC),
    B("SSEₚ = model gabungan (pooled); SSE₁, SSE₂ = model per kelompok"),
])

# ================= BAGIAN B =================
d.section("B", "Regresi Nonlinier")

d.content("Linier vs Nonlinier: dalam PARAMETER", [
    H("Kuncinya: linier/nonlinier mengacu pada PARAMETER, bukan variabel"),
    SPACER(),
    H("Linier dalam parameter (OLS tetap bisa dipakai)"),
    M("Y = β₀ + β₁X² + ε      (substitusi Z = X²)"),
    M("Y = β₀ + β₁·ln(X) + ε   (substitusi Z = ln X)"),
    SPACER(),
    H("Nonlinier dalam parameter (perlu metode numerik)"),
    M("Y = β₀·exp(β₁X) + ε          (β₁ di eksponen)"),
    M("Y = β₀/(1+β₁·exp(−β₂X)) + ε   (logistik)"),
    NOTE("Uji cepat: bila turunan ∂Y/∂βⱼ masih memuat parameter, model nonlinier dalam parameter."),
])

d.content("Model yang Dapat Dilinierkan (Intrinsik)", [
    H("Transformasi ke bentuk linier"),
    MONO("Model Power:   Y = β0·X^β1·ε"),
    MONO("  → ln Y = ln β0 + β1·ln X + ln ε   (linier)"),
    SPACER(2),
    MONO("Eksponensial:  Y = β0·exp(β1 X)·ε"),
    MONO("  → ln Y = ln β0 + β1·X + ln ε      (linier)"),
    SPACER(2),
    MONO("Resiprokal:    Y = 1/(β0 + β1 X + ε)"),
    MONO("  → 1/Y = β0 + β1 X + ε             (linier)"),
    NOTE("PERHATIAN: transformasi mengubah struktur error. Error MULTIPLIKATIF menjadi ADITIF setelah log — asumsi harus dicek pada skala yang ditransformasi."),
])

d.content("Model Nonlinier Intrinsik (Wajib Numerik)", [
    H("Tidak dapat dilinierkan — estimasi iteratif"),
    M("Logistik:        Y = K/(1 + a·exp(−bX)) + ε"),
    M("Gompertz:        Y = a·exp(−b·exp(−cX)) + ε"),
    M("Michaelis-Menten:Y = Vmax·X/(Km + X) + ε"),
    M("Asymptotik:      Y = θ₁ − θ₂·exp(−θ₃X) + ε"),
    SPACER(),
    B("K, Vmax = nilai asimptot; b, θ₃ = laju; Km = konsentrasi separuh Vmax"),
    NOTE("Aplikasi: pertumbuhan populasi, kinetika enzim, difusi teknologi, dosis-respon."),
])

d.content("Least Squares Nonlinier — Prinsip", [
    H("Fungsi objektif"),
    M("S(β) = Σᵢ [ Yᵢ − f(Xᵢ, β) ]²  →  minimum", sz=20),
    SPACER(),
    B("Turunan ∂S/∂β = 0 menghasilkan persamaan yang TIDAK linier terhadap β"),
    B("Tidak ada solusi tertutup (closed-form) seperti (X'X)⁻¹X'Y"),
    B("Solusi: metode NUMERIK ITERATIF (Gauss-Newton, Levenberg-Marquardt, Newton-Raphson)"),
    NOTE("Ide semua metode iteratif: mulai dari tebakan awal β⁽⁰⁾, perbaiki bertahap hingga konvergen."),
])

d.content("Gauss-Newton — Turunan (1)", [
    STEP(1, "Ekspansi Taylor orde-1 f di sekitar tebakan β⁽⁰⁾:"),
    M("f(Xᵢ,β) ≈ f(Xᵢ,β⁽⁰⁾) + Σⱼ [∂f/∂βⱼ]|β⁽⁰⁾ · (βⱼ − βⱼ⁽⁰⁾)"),
    STEP(2, "Definisikan matriks Jacobian F dan koreksi δ:"),
    M("Fᵢⱼ = ∂f(Xᵢ,β)/∂βⱼ |β⁽⁰⁾   ;   δ = β − β⁽⁰⁾"),
    STEP(3, "Definisikan pseudo-residual z:"),
    M("z = Y − f⁽⁰⁾   (selisih data dengan nilai fungsi di β⁽⁰⁾)"),
    STEP(4, "Model terlinierisasi menjadi bentuk regresi linier atas δ:"),
    M("z ≈ F·δ", sz=20, color=NAVY),
])

d.content("Gauss-Newton — Turunan (2)", [
    STEP(5, "Terapkan OLS pada bentuk linier z ≈ Fδ (analogi β̂=(X'X)⁻¹X'Y):"),
    M("δ̂ = (F'F)⁻¹ F'z", sz=22, color=REDC),
    STEP(6, "Perbarui parameter:"),
    M("β⁽ᵐ⁺¹⁾ = β⁽ᵐ⁾ + δ̂", sz=20),
    STEP(7, "Ulangi langkah 1–6 dengan β⁽ᵐ⁺¹⁾ hingga konvergen:"),
    M("‖β⁽ᵐ⁺¹⁾ − β⁽ᵐ⁾‖ < ε (toleransi)"),
    NOTE("Gauss-Newton = menerapkan OLS berulang kali pada model yang dilinierkan lokal di sekitar tebakan saat ini."),
])

d.content("Algoritma Gauss-Newton (ringkas)", [
    MONO("Input : data (X,Y), fungsi f, tebakan awal b0, toleransi eps"),
    MONO("ULANG:"),
    MONO("  1. hitung f(m) = f(X, b(m))"),
    MONO("  2. z = Y - f(m)                 # pseudo-residual"),
    MONO("  3. F = matriks Jacobian (df/dbeta)"),
    MONO("  4. delta = inv(F'F) @ F' @ z    # koreksi"),
    MONO("  5. b(m+1) = b(m) + delta"),
    MONO("  6. jika |delta| < eps -> BERHENTI"),
    SPACER(),
    H("Varian yang lebih stabil"),
    M("Levenberg-Marquardt: δ = (F'F + λI)⁻¹F'z", sz=16),
    B("λ besar → langkah kecil (gradient descent); λ kecil → seperti Gauss-Newton"),
])

d.content("Contoh: Estimasi Model Eksponensial", [
    H("Model: Y = β₀·exp(β₁X) + ε"),
    H("Turunan parsial (untuk Jacobian)"),
    M("∂f/∂β₀ = exp(β₁X)      ∂f/∂β₁ = β₀·X·exp(β₁X)", sz=17),
    SPACER(),
    H("Nilai awal via linierisasi"),
    B("ln Y = ln β₀ + β₁X → regresi linier → dapat β₀⁽⁰⁾, β₁⁽⁰⁾"),
    B("Gunakan sebagai tebakan awal untuk iterasi Gauss-Newton"),
    NOTE("Strategi umum memilih nilai awal: linierisasi, metode grafis, subset data, atau grid search."),
])

d.boxed("Inferensi Model Nonlinier (Aproksimasi)", [
    M("σ̂² = S(β̂)/(n−p)", sz=17),
    M("Var(β̂) ≈ σ̂²·(F̂'F̂)⁻¹   (F̂ = Jacobian di β̂)", sz=17),
    M("CI: β̂ⱼ ± t(α/2, n−p)·√(σ̂²·[(F̂'F̂)⁻¹]ⱼⱼ)", sz=16),
], box_title="Catatan penting:",
   box_paras=[P("Semua inferensi pada model nonlinier bersifat APROKSIMASI (valid asimtotik untuk n besar). Dekomposisi SST=SSR+SSE tidak selalu berlaku → R² bisa menyesatkan.", sz=14, algn="ctr")])

# ================= Python =================
d.section("C", "Praktik Python")

d.code("Praktik 1 — Regresi Dummy (One-Hot Encoding)",
    [P("Kategori otomatis diubah menjadi dummy; satu level jadi referensi.", sz=15)],
    [
        "import pandas as pd",
        "import statsmodels.formula.api as smf",
        "",
        "df = pd.DataFrame({",
        "   'gaji':[5,6,8,9,12,11,15,16],",
        "   'didik':['SMA','SMA','S1','S1','S2','S2','S3','S3']})",
        "",
        "# C() = treat as categorical; SMA otomatis jadi referensi",
        "model = smf.ols('gaji ~ C(didik)', data=df).fit()",
        "print(model.params)",
        "",
        "# Model interaksi dummy x kontinu:",
        "# smf.ols('Y ~ X * C(grup)', data=df).fit()",
        "#   '*' menghasilkan X, C(grup), dan interaksinya sekaligus",
    ],
    [NOTE("Notasi formula: '+' menambah prediktor, ':' interaksi saja, '*' efek utama + interaksi.")])

d.code("Praktik 2 — Regresi Nonlinier (curve_fit)",
    [P("scipy.optimize.curve_fit memakai Levenberg-Marquardt secara internal.", sz=15)],
    [
        "import numpy as np",
        "from scipy.optimize import curve_fit",
        "",
        "def f(X, b0, b1):        # model eksponensial",
        "    return b0 * np.exp(b1 * X)",
        "",
        "X = np.array([1,2,3,4,5], dtype=float)",
        "Y = np.array([3.0,4.5,7.0,10.2,15.5])",
        "",
        "p0 = [3.0, 0.26]         # tebakan awal (dari linierisasi)",
        "params, cov = curve_fit(f, X, Y, p0=p0)",
        "print('b0, b1 =', params)",
        "",
        "se = np.sqrt(np.diag(cov))   # standard error aproksimasi",
        "print('SE =', se)",
    ],
    [NOTE("cov adalah aproksimasi Var(β̂) ≈ σ̂²(F̂'F̂)⁻¹. Nilai awal p0 yang baik mempercepat & menstabilkan konvergensi.")])

d.code("Praktik 3 — Model Pertumbuhan Logistik + Plot",
    [P("Contoh fitting kurva logistik dan visualisasi hasilnya.", sz=15)],
    [
        "import numpy as np, matplotlib.pyplot as plt",
        "from scipy.optimize import curve_fit",
        "",
        "def logistic(X, K, a, b):",
        "    return K / (1 + a*np.exp(-b*X))",
        "",
        "params, _ = curve_fit(logistic, X, Y,",
        "                      p0=[max(Y), 50, 0.3], maxfev=10000)",
        "K, a, b = params",
        "",
        "xs = np.linspace(X.min(), X.max(), 200)",
        "plt.scatter(X, Y, label='Data')",
        "plt.plot(xs, logistic(xs, *params), 'r-', label='Fit logistik')",
        "plt.legend(); plt.title(f'K={K:.1f}, b={b:.2f}'); plt.show()",
    ],
    [NOTE("maxfev menaikkan batas iterasi bila konvergensi lambat. Selalu periksa kecocokan lewat plot residual.")])

d.boxed("Ringkasan Rumus Kunci Minggu 4", [
    M("Dummy: k kategori → (k−1) variabel dummy", sz=16),
    M("Interaksi: Y = β₀ + β₁X + β₂D + β₃(X·D) + ε", sz=16),
    M("Gauss-Newton: δ̂ = (F'F)⁻¹F'z ;  β⁽ᵐ⁺¹⁾ = β⁽ᵐ⁾ + δ̂", sz=16),
    M("Var(β̂) ≈ σ̂²(F̂'F̂)⁻¹   (aproksimasi)", sz=16),
], box_title="Benang merah:",
   box_paras=[P("Dummy memperluas regresi linier ke data kategorik (tetap OLS). Regresi nonlinier memakai OLS berulang pada model yang dilinierkan lokal (Gauss-Newton) ketika parameter masuk secara nonlinier.", sz=13, algn="ctr")])

d.title_slide(["TERIMA KASIH", "Selesai Minggu 1–4"],
              ["Latihan: tuliskan model dummy 3 kategori + interaksi dan interpretasikan",
               "Lakukan satu iterasi Gauss-Newton manual untuk Y = β₀(1−exp(−β₁X))"])

d.save("/projects/sandbox/Materi_Pemodelan_Statistika/PPT_Minggu_04_Dummy_Nonlinier.pptx")
print("Week 4 done:", len(d.slides), "slides")
