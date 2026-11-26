**Tabel 5. Estimasi regresi logistik biner untuk high-engagement (Y = 1 jika total engagement > 2; N = 3.171)**

| Variabel prediktor             | β       | SE     | Wald z   | p      | OR     | 95% CI           | VIF    |
|--------------------------------|---------|--------|----------|--------|--------|------------------|--------|
| Konstanta                      | -1,6527 | 0,0897 | -18,4273 | <0,001 | 0,1915 | [0,1607; 0,2283] | —      |
| Topik: Doom Spending           | -0,8600 | 0,1027 | -8,3716  | <0,001 | 0,4232 | [0,3460; 0,5175] | 1,0638 |
| Sentimen positif (ref: netral) | -0,1322 | 0,1233 | -1,0721  | 0,2837 | 0,8762 | [0,6881; 1,1157] | 1,1839 |
| Sentimen negatif (ref: netral) | +0,1038 | 0,1417 | +0,7328  | 0,4637 | 1,1094 | [0,8404; 1,4645] | 1,0824 |
| Panjang teks (per kata)        | +0,0230 | 0,0024 | +9,4883  | <0,001 | 1,0232 | [1,0184; 1,0281] | 1,1593 |
| Keberadaan media               | +1,3775 | 0,1367 | +10,0756 | <0,001 | 3,9649 | [3,0329; 5,1833] | 1,0256 |

*Catatan. β = koefisien log-odds; OR = exp(β); CI = confidence interval. VIF dihitung dari matriks prediktor tanpa konstanta. Nagelkerke R² = 0,1069; AUC = 0,6775.*
