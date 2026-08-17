# -*- coding: utf-8 -*-
"""Week 2: Pengujian Parameter Model Regresi - detailed derivations."""
from pptx_engine import *

d = Deck(footer="Pemodelan Statistika (SD234306)  |  Minggu 2 - Pengujian Parameter  |  ITS Sains Data")

d.title_slide(
    ["MINGGU 2", "Pengujian Parameter Model Regresi Linier Berganda"],
    ["Pemodelan Statistika (SD234306)", "Program Studi Sains Data - ITS",
     "Tabel ANOVA - Uji F - Uji t - Analisis Residual - Praktik Python"])

d.content("Peta Materi Pertemuan 2", [
    H("Sub-CPMK"),
    B("Membuat Tabel ANOVA pendekatan matriks melalui dekomposisi model regresi"),
    B("Melakukan pengujian hipotesis serentak (F) dan parsial (t)"),
    B("Menganalisis error secara visual dan inferensia"),
    SPACER(),
    H("Alur Bahasan"),
    B("Dekomposisi SST=SSR+SSE (dengan bukti)  →  Tabel ANOVA"),
    B("Turunan statistik uji F  →  Turunan Var(β̂) & statistik uji t"),
    B("Interval kepercayaan  →  General Linear Test"),
    B("Analisis residual (visual + uji formal)  →  Leverage & Cook's D  →  Python"),
])

# ============ SECTION 1 ============
d.section("1", "Dekomposisi Jumlah Kuadrat")

d.content("Identitas Dasar: SST = SSR + SSE", [
    H("Titik awal: pisahkan simpangan tiap data terhadap rata-rata"),
    M("(Yᵢ − ȳ) = (Ŷᵢ − ȳ) + (Yᵢ − Ŷᵢ)", sz=21),
    B("(Yᵢ − ȳ)   : simpangan total data terhadap rata-rata"),
    B("(Ŷᵢ − ȳ)   : bagian yang DIJELASKAN garis regresi"),
    B("(Yᵢ − Ŷᵢ)  : residual, bagian yang TIDAK terjelaskan"),
    SPACER(),
    H("Kuadratkan lalu jumlahkan seluruh i"),
    M("Σ(Yᵢ−ȳ)² = Σ(Ŷᵢ−ȳ)² + Σ(Yᵢ−Ŷᵢ)² + 2Σ(Ŷᵢ−ȳ)(Yᵢ−Ŷᵢ)", sz=16),
    NOTE("Kita akan buktikan suku silang (cross-product) terakhir = 0, sehingga tersisa SST = SSR + SSE."),
])

d.content("Bukti Suku Silang = 0", [
    STEP(1, "Tinjau suku silang (faktor 2 diabaikan sementara):"),
    M("Σ(Ŷᵢ−ȳ)(Yᵢ−Ŷᵢ) = Σ(Ŷᵢ−ȳ)eᵢ ,  dengan eᵢ = Yᵢ−Ŷᵢ"),
    STEP(2, "Pecah menjadi dua bagian:"),
    M("= Σ Ŷᵢeᵢ − ȳ Σ eᵢ"),
    STEP(3, "Sifat OLS (dari persamaan normal): Σeᵢ = 0 dan ΣŶᵢeᵢ = 0"),
    B("Σeᵢ = 0 berasal dari persamaan normal terkait β̂₀"),
    B("ΣXᵢⱼeᵢ = 0 → karena Ŷᵢ kombinasi linier Xᵢⱼ, maka ΣŶᵢeᵢ = 0"),
    STEP(4, "Substitusi:"),
    M("= 0 − ȳ·0 = 0   ∎", sz=20, color=REDC),
    NOTE("Secara matriks: residual e = (I−H)Y ortogonal terhadap ruang kolom X, sehingga Ŷ'e = 0."),
])

d.boxed("Tabel ANOVA (Pendekatan Matriks)", [
    MONO("Sumber   | df      | Sum of Squares (SS)     | Mean Square"),
    MONO("---------+---------+-------------------------+-------------"),
    MONO("Regresi  | p       | SSR = β̂'X'Y − nȳ²       | MSR=SSR/p"),
    MONO("Error    | n−p−1   | SSE = Y'Y − β̂'X'Y       | MSE=SSE/(n−p−1)"),
    MONO("Total    | n−1     | SST = Y'Y − nȳ²         |"),
], box_title="Statistik uji serentak:",
   box_paras=[M("F = MSR / MSE", sz=20, color=REDC),
              P("MSE adalah estimator tak bias untuk σ². Derajat bebas: p (regresi), n−p−1 (error), n−1 (total).", sz=13, i=True, algn="ctr")])

# ============ SECTION 2 ============
d.section("2", "Uji Serentak (Uji F)")

d.content("Uji F — Konstruksi & Logika", [
    H("Hipotesis"),
    M("H₀ : β₁ = β₂ = … = βₚ = 0", sz=19),
    M("H₁ : minimal ada satu βⱼ ≠ 0 ,  j = 1,…,p", sz=19),
    SPACER(),
    H("Dari mana bentuk F berasal?"),
    B("Bila H₀ benar: SSR/σ² ~ χ²(p) dan SSE/σ² ~ χ²(n−p−1), keduanya independen"),
    B("Rasio dua khi-kuadrat dibagi df masing-masing → berdistribusi F"),
    M("F = (SSR/σ²)/p ÷ (SSE/σ²)/(n−p−1) = (SSR/p)/(SSE/(n−p−1)) = MSR/MSE", sz=15),
    SPACER(),
    H("Keputusan"),
    B("Tolak H₀ jika F(hitung) > F(α; p, n−p−1)  atau  p-value < α"),
    NOTE("σ² saling hilang pada rasio, sehingga F dapat dihitung tanpa mengetahui σ²."),
])

d.content("Hubungan F dengan R²", [
    STEP(1, "Bagi pembilang & penyebut MSR/MSE dengan SST:"),
    M("F = (SSR/p)/(SSE/(n−p−1))"),
    STEP(2, "Substitusi SSR = R²·SST dan SSE = (1−R²)·SST:"),
    M("F = (R²·SST / p) / ((1−R²)·SST / (n−p−1))"),
    STEP(3, "SST tereliminasi:"),
    M("F = [R²/p] / [(1−R²)/(n−p−1)]", sz=20, color=REDC),
    NOTE("Semakin besar R², semakin besar F → model makin signifikan. F dan R² mengukur hal yang berkaitan."),
])

# ============ SECTION 3 ============
d.section("3", "Variansi β̂ & Uji Parsial (Uji t)")

d.content("Turunan Var(β̂) = σ²(X'X)⁻¹", [
    STEP(1, "Tulis β̂ sebagai fungsi linier dari Y. Misal A = (X'X)⁻¹X' (matriks konstanta):"),
    M("β̂ = (X'X)⁻¹X'Y = AY"),
    STEP(2, "Gunakan sifat: untuk konstanta A, Var(AY) = A·Var(Y)·A'"),
    M("Var(β̂) = A Var(Y) A'"),
    STEP(3, "Karena Y = Xβ+ε dan Var(ε)=σ²I, maka Var(Y) = σ²I:"),
    M("Var(β̂) = A (σ²I) A' = σ² A A'"),
    STEP(4, "Substitusi A = (X'X)⁻¹X' dan sederhanakan (ingat (X'X)⁻¹ simetris):"),
    M("A A' = (X'X)⁻¹X' · X(X'X)⁻¹ = (X'X)⁻¹(X'X)(X'X)⁻¹ = (X'X)⁻¹"),
    M("⟹  Var(β̂) = σ²(X'X)⁻¹", sz=22, color=REDC),
])

d.content("Matriks Variansi-Kovariansi", [
    M("Var(β̂) = σ²(X'X)⁻¹", sz=20),
    MONO("             [ c00  c01  ...  c0p ]"),
    MONO(" (X'X)^-1 =  [ c10  c11  ...  c1p ]"),
    MONO("             [  .    .    .    .  ]"),
    MONO("             [ cp0  cp1  ...  cpp ]"),
    SPACER(),
    B("Diagonal cⱼⱼ → Var(β̂ⱼ) = σ²·cⱼⱼ (ditaksir MSE·cⱼⱼ)"),
    B("Off-diagonal cⱼₖ → kovariansi antara β̂ⱼ dan β̂ₖ"),
    M("SE(β̂ⱼ) = √(MSE · cⱼⱼ)", sz=19, color=NAVY),
])

d.content("Uji t — Parsial", [
    H("Hipotesis (untuk masing-masing βⱼ)"),
    M("H₀ : βⱼ = 0     vs     H₁ : βⱼ ≠ 0", sz=19),
    SPACER(),
    H("Konstruksi statistik uji"),
    B("Di bawah normalitas: β̂ⱼ ~ N(βⱼ, σ²cⱼⱼ)"),
    B("Standarisasi lalu ganti σ² dengan taksiran MSE (df = n−p−1) → distribusi t"),
    M("t = (β̂ⱼ − 0) / SE(β̂ⱼ) = β̂ⱼ / √(MSE·cⱼⱼ)", sz=20, color=REDC),
    SPACER(),
    H("Keputusan"),
    B("Tolak H₀ jika |t(hitung)| > t(α/2; n−p−1)  atau  p-value < α"),
    NOTE("cⱼⱼ = elemen diagonal ke-j dari (X'X)⁻¹ (indeks mulai 0 untuk intercept)."),
])

d.content("Contoh Uji t (numerik)", [
    H("Diketahui"),
    B("β̂₁ = 1.85 ;  MSE = 0.75 ;  c₁₁ = 0.12 ;  n=6, p=2 → df=3"),
    SPACER(),
    STEP(1, "Standard error:"),
    M("SE(β̂₁) = √(0.75 × 0.12) = √0.09 = 0.30"),
    STEP(2, "Statistik uji:"),
    M("t = 1.85 / 0.30 = 6.167"),
    STEP(3, "Bandingkan dengan t(0.025; 3) = 3.182"),
    M("|6.167| > 3.182  →  Tolak H₀", sz=19, color=REDC),
    B("Kesimpulan: X₁ berpengaruh signifikan terhadap Y"),
])

d.boxed("Interval Kepercayaan Parameter", [
    H("CI (1−α)100% untuk βⱼ"),
    M("β̂ⱼ ± t(α/2; n−p−1) · √(MSE·cⱼⱼ)", sz=20),
], box_title="Interpretasi:",
   box_paras=[P("Jika interval TIDAK memuat nol → βⱼ signifikan (konsisten dengan uji-t dua arah). Jika memuat nol → tidak cukup bukti bahwa Xⱼ berpengaruh.", sz=14, algn="ctr")])

# ============ SECTION 4 ============
d.section("4", "General Linear Test")

d.content("Extra Sum of Squares — Uji Sekelompok Prediktor", [
    H("Bandingkan model Full vs Reduced"),
    B("Full    : semua p prediktor → SSE_F, df = n−p−1"),
    B("Reduced : hanya q prediktor pertama (q<p) → SSE_R, df = n−q−1"),
    SPACER(),
    H("Hipotesis"),
    M("H₀ : β(q+1) = … = βₚ = 0", sz=18),
    H("Statistik uji"),
    M("F = [(SSE_R − SSE_F)/(p−q)] / [SSE_F/(n−p−1)]", sz=18, color=REDC),
    B("Distribusi di bawah H₀: F ~ F(p−q, n−p−1)"),
    NOTE("SSE_R − SSE_F = penurunan error karena menambah prediktor X(q+1)…Xp. Jika penurunan signifikan, kelompok prediktor tersebut berguna."),
])

# ============ SECTION 5 ============
d.section("5", "Analisis Residual")

d.content("Jenis-jenis Residual", [
    H("Empat bentuk residual"),
    M("Biasa:            eᵢ = Yᵢ − Ŷᵢ", sz=17),
    M("Standardized:     dᵢ = eᵢ / √MSE", sz=17),
    M("Studentized(int): rᵢ = eᵢ / √(MSE(1−hᵢᵢ))", sz=17),
    M("Stud. deleted:    tᵢ = eᵢ / √(MSE₍ᵢ₎(1−hᵢᵢ))", sz=17),
    SPACER(),
    B("hᵢᵢ = elemen diagonal Hat Matrix H = X(X'X)⁻¹X'"),
    B("tᵢ mengikuti distribusi t(n−p−2) → dipakai untuk deteksi OUTLIER"),
    NOTE("Var(eᵢ) = σ²(1−hᵢᵢ) tidak konstan, karena itu studentizing (membagi dengan √(1−hᵢᵢ)) membuat residual sebanding."),
])

d.content("Pemeriksaan Asumsi — Visual", [
    H("1. Plot residual vs fitted (e vs Ŷ)"),
    B("Acak, pita sejajar → asumsi OK"),
    B("Pola melengkung → hubungan non-linier"),
    B("Pola corong (membesar/mengecil) → heteroskedastisitas"),
    SPACER(),
    H("2. Normal Q-Q Plot"),
    B("Titik mengikuti garis lurus → residual normal"),
    B("Menyimpang di ekor → tidak normal"),
    SPACER(),
    H("3. Plot residual vs urutan waktu/observasi"),
    B("Pola bergelombang / berurutan → indikasi autokorelasi"),
])

d.content("Uji Formal Asumsi", [
    H("Normalitas"),
    B("Kolmogorov-Smirnov: D = max|Fn(x)−F₀(x)|"),
    B("Shapiro-Wilk (n≤50); Anderson-Darling (sensitif di ekor)"),
    SPACER(),
    H("Homoskedastisitas"),
    B("Breusch-Pagan: regresi e² pada X → BP = n·R²aux ~ χ²(p)"),
    B("Glejser: regresi |e| pada X ; Goldfeld-Quandt: rasio SSE dua kelompok"),
    SPACER(),
    H("Independensi (Autokorelasi)"),
    M("d = Σᵢ₌₂ⁿ (eᵢ − eᵢ₋₁)² / Σᵢ₌₁ⁿ eᵢ²", sz=18),
    B("0 ≤ d ≤ 4 ;  d≈2 tidak ada autokorelasi ;  d≈0 positif ;  d≈4 negatif"),
    B("Hubungan: d ≈ 2(1 − ρ̂)"),
])

d.content("Durbin-Watson — Aturan Keputusan", [
    MONO("Kondisi                 | Keputusan"),
    MONO("------------------------+-----------------------------"),
    MONO("0 < d < dL              | Tolak H0 (autokorelasi +)"),
    MONO("dL <= d <= dU           | Inconclusive"),
    MONO("dU < d < 4-dU           | Gagal tolak H0 (tak ada)"),
    MONO("4-dU <= d <= 4-dL       | Inconclusive"),
    MONO("4-dL < d < 4            | Tolak H0 (autokorelasi -)"),
    SPACER(),
    B("dL dan dU dibaca dari tabel Durbin-Watson berdasarkan n dan p"),
    NOTE("Contoh: d=0.85, n=25, p=2 → dL=1.206, dU=1.550. Karena d<dL → tolak H₀ (ada autokorelasi positif)."),
])

d.content("Leverage & Titik Berpengaruh", [
    H("Leverage (pengaruh pada arah X)"),
    M("hᵢᵢ = xᵢ'(X'X)⁻¹xᵢ ;  0 ≤ hᵢᵢ ≤ 1 ;  Σhᵢᵢ = p+1"),
    B("High leverage bila hᵢᵢ > 2(p+1)/n"),
    SPACER(),
    H("Cook's Distance (pengaruh pada seluruh β̂)"),
    M("Dᵢ = [rᵢ²/(p+1)] · [hᵢᵢ/(1−hᵢᵢ)]", sz=18),
    B("Berpengaruh (influential) bila Dᵢ > 1 (rule of thumb)"),
    SPACER(),
    H("Diagnostik lain"),
    M("DFFITSᵢ : |DFFITSᵢ| > 2√((p+1)/n)   ;   DFBETAS : > 2/√n", sz=16),
])

# ============ SECTION 6 ============
d.section("6", "Praktik Python")

d.code("Praktik 1 — ANOVA, Uji F & Uji t",
    [P("statsmodels menyediakan tabel ANOVA, F-statistik, dan uji-t sekaligus.", sz=15)],
    [
        "import statsmodels.api as sm",
        "import statsmodels.formula.api as smf",
        "import pandas as pd",
        "",
        "df = pd.DataFrame({'Y':[65,70,75,80,85,78,82,90],",
        "                   'X1':[3,4,5,6,7,5,6,8],",
        "                   'X2':[95,100,105,110,108,102,112,115]})",
        "",
        "model = smf.ols('Y ~ X1 + X2', data=df).fit()",
        "",
        "print(model.fvalue, model.f_pvalue)   # Uji F serentak",
        "print(model.tvalues)                  # statistik t tiap koef",
        "print(model.pvalues)                  # p-value uji t",
        "print(sm.stats.anova_lm(model))       # Tabel ANOVA",
    ],
    [NOTE("model.bse memberi standard error SE(β̂ⱼ) = √(MSE·cⱼⱼ).")])

d.code("Praktik 2 — Diagnostik Residual",
    [P("Uji normalitas, homoskedastisitas, dan autokorelasi atas residual model.", sz=15)],
    [
        "import statsmodels.api as sm",
        "from statsmodels.stats.diagnostic import het_breuschpagan",
        "from statsmodels.stats.stattools import durbin_watson",
        "from scipy import stats",
        "",
        "resid = model.resid",
        "",
        "# Normalitas (Shapiro-Wilk)",
        "print(stats.shapiro(resid))",
        "",
        "# Homoskedastisitas (Breusch-Pagan)",
        "bp = het_breuschpagan(resid, model.model.exog)",
        "print('BP stat, p-value:', bp[0], bp[1])",
        "",
        "# Autokorelasi (Durbin-Watson)",
        "print('DW =', durbin_watson(resid))",
    ],
    [NOTE("Aturan cepat DW: nilai mendekati 2 menandakan tidak ada autokorelasi.")])

d.code("Praktik 3 — Plot Diagnostik & Leverage",
    [P("Visualisasi residual dan identifikasi titik berpengaruh (Cook's D).", sz=15)],
    [
        "import matplotlib.pyplot as plt",
        "import numpy as np",
        "",
        "infl = model.get_influence()",
        "resid = model.resid",
        "fitted = model.fittedvalues",
        "",
        "# 1) Residual vs Fitted",
        "plt.scatter(fitted, resid); plt.axhline(0, color='r')",
        "plt.xlabel('Fitted'); plt.ylabel('Residual'); plt.show()",
        "",
        "# 2) Normal Q-Q",
        "sm.qqplot(resid, line='45', fit=True); plt.show()",
        "",
        "# 3) Cook's Distance",
        "cooks = infl.cooks_distance[0]",
        "plt.stem(np.arange(len(cooks)), cooks); plt.show()",
    ],
    [NOTE("Titik dengan Cook's D > 1 perlu diperiksa sebagai kandidat observasi berpengaruh.")])

d.boxed("Ringkasan Rumus Kunci Minggu 2", [
    M("F = MSR/MSE = [R²/p]/[(1−R²)/(n−p−1)]      (uji serentak)", sz=15),
    M("t = β̂ⱼ/√(MSE·cⱼⱼ)                          (uji parsial)", sz=15),
    M("Var(β̂) = σ²(X'X)⁻¹                          (variansi estimator)", sz=15),
    M("d = Σ(eᵢ−eᵢ₋₁)²/Σeᵢ²                        (Durbin-Watson)", sz=15),
    M("Dᵢ = [rᵢ²/(p+1)]·[hᵢᵢ/(1−hᵢᵢ)]             (Cook's Distance)", sz=15),
], box_title="Inti pertemuan:",
   box_paras=[P("Dekomposisi SST=SSR+SSE melahirkan tabel ANOVA & uji F; Var(β̂)=σ²(X'X)⁻¹ melahirkan SE & uji t; residual menguji kelayakan asumsi model.", sz=14, algn="ctr")])

d.title_slide(["TERIMA KASIH", "Lanjut ke Minggu 3: Multikolinearitas"],
              ["Latihan: buktikan cross-product = 0 secara matriks (Ŷ'e = 0)",
               "Kerjakan Praktik Python 1–3 pada data Anda sendiri"])

d.save("/projects/sandbox/Materi_Pemodelan_Statistika/PPT_Minggu_02_Pengujian_Parameter.pptx")
print("Week 2 done:", len(d.slides), "slides")
