**Tabel 12. Regresi linear sederhana dan berganda pada log(1 + total engagement)**

| Variabel                | Model 1 B (SE)   | Model 1 p   | Model 2 B (SE)   | Model 2 p   | Model 2 95% CI     | VIF    | Efek geometrik (%)   |
|-------------------------|------------------|-------------|------------------|-------------|--------------------|--------|----------------------|
| Konstanta               | 0,6224 (0,0337)  | <0,001      | 0,8113 (0,0455)  | <0,001      | [0,7221; 0,9005]   | —      | —                    |
| Topik: Doom Spending    | —                | —           | -0,4461 (0,0549) | <0,001      | [-0,5537; -0,3386] | 1,0638 | -35,99               |
| Sentimen positif        | —                | —           | -0,1639 (0,0596) | 0,0060      | [-0,2808; -0,0471] | 1,1839 | -15,12               |
| Sentimen negatif        | —                | —           | -0,0256 (0,0723) | 0,7233      | [-0,1672; 0,1160]  | 1,0824 | -2,53                |
| Panjang teks (per kata) | 0,0108 (0,0012)  | <0,001      | 0,0131 (0,0014)  | <0,001      | [0,0102; 0,0159]   | 1,1593 | 1,31                 |
| Keberadaan media        | —                | —           | 0,9435 (0,1171)  | <0,001      | [0,7141; 1,1730]   | 1,0256 | 156,91               |

*Catatan. Model 1 = regresi sederhana panjang teks; Model 2 = regresi berganda dengan topik, sentimen, panjang teks, dan media. SE Model 2 robust HC3. Efek geometrik = 100 × (exp(β) − 1), yaitu perubahan persentase pada geometric mean engagement.*
