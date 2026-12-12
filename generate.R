# Every Source Data cell reproduced in this repository: R runif() after set.seed(42) and set.seed(123).
# One line per group column, in stream order; the comment gives the sheet and cells of Source Data.xlsx.
# runif(n, min, max) returns min + (max - min) * u for the next n uniforms u of the seeded stream.

set.seed(42)
invisible(runif(833))                              # draws 0-832: not found in the Source Data
figs8j_lesion_area_control <- runif(8, 19, 32)     # Figs8!B20:B27, draws 833-840
figs8j_lesion_area_itgb6cko <- runif(8, 4, 16)     # Figs8!C20:C27, draws 841-848
figs8j_lesion_area_cx3cl1cko <- runif(8, 5, 15)    # Figs8!D20:D27, draws 849-856
figs8j_lesion_area_itgb6ckop_cx3cl1 <- runif(8, 17, 38) # Figs8!E20:E27, draws 857-864
invisible(runif(303))                              # draws 865-1167: not found in the Source Data
figs1e_ki67p_d41_igg <- runif(8, 34, 54)           # Figs1!L30:L37, draws 1168-1175
figs1e_ki67p_d41_resistant <- runif(11, 36, 50)    # Figs1!M30:M40, draws 1176-1186
figs1e_ki67p_d41_sensitive <- runif(7, 30, 50)     # Figs1!N30:N36, draws 1187-1193
invisible(runif(4))                                # draws 1194-1197: not found in the Source Data
figs1f_cas3p_d41_igg <- runif(8, 0.25, 4)          # Figs1!L44:L51, draws 1198-1205
figs1f_cas3p_d41_resistant <- runif(11, 0.5, 5)    # Figs1!M44:M54, draws 1206-1216
figs1f_cas3p_d41_sensitive <- runif(7, 6.9, 15)    # Figs1!N44:N50, draws 1217-1223
figs1d_cd276p_d41_igg <- runif(8, 45, 68)          # Figs1!L17:L24, draws 1224-1231
figs1d_cd276p_d41_resistant <- runif(11, 48, 65)   # Figs1!M17:M27, draws 1232-1242
figs1d_cd276p_d41_sensitive <- runif(7, 44, 65)    # Figs1!N17:N23, draws 1243-1249
invisible(runif(154))                              # draws 1250-1403: not found in the Source Data
fig2g_ki67p_ctl <- runif(8, 31, 56)                # Fig2!G25:G32, draws 1404-1411
fig2g_ki67p_cko <- runif(8, 28, 52)                # Fig2!H25:H32, draws 1412-1419
invisible(runif(16))                               # draws 1420-1435: not found in the Source Data
fig2g_cas3_in_tumors_ctl <- runif(8, 0.4, 3.7)     # Fig2!L25:L32, draws 1436-1443
fig2g_cas3_in_tumors_cko <- runif(8, 0.8, 4.2)     # Fig2!M25:M32, draws 1444-1451
invisible(runif(120))                              # draws 1452-1571: not found in the Source Data
fig6e_ki67p_ctlp_acd276 <- runif(8, 32, 58)        # Fig6!B25:B32, draws 1572-1579
fig6e_ki67p_aitgb6p_acd276 <- runif(8, 24, 50)     # Fig6!C25:C32, draws 1580-1587
fig6e_ki67p_acx3cl1p_acd276 <- runif(8, 28, 51)    # Fig6!D25:D32, draws 1588-1595
fig6e_ki67p_acx3cr1p_acd276 <- runif(8, 21, 52)    # Fig6!E25:E32, draws 1596-1603
fig6e_ki67p_aitgb6p_cx3cl1p_acd276 <- runif(8, 29, 52) # Fig6!F25:F32, draws 1604-1611
fig6g_cas3_in_tumors_ctlp_acd276 <- runif(8, 0.4, 3.6) # Fig6!B38:B45, draws 1612-1619
fig6g_cas3_in_tumors_aitgb6p_acd276 <- runif(8, 7.8, 13.5) # Fig6!C38:C45, draws 1620-1627
fig6g_cas3_in_tumors_acx3cl1p_acd276 <- runif(8, 6.9, 15) # Fig6!D38:D45, draws 1628-1635
fig6g_cas3_in_tumors_acx3cr1p_acd276 <- runif(8, 8.8, 14.9) # Fig6!E38:E45, draws 1636-1643
fig6g_cas3_in_tumors_aitgb6p_cx3cl1p_acd276 <- runif(8, 0.1, 3.9) # Fig6!F38:F45, draws 1644-1651
invisible(runif(48))                               # draws 1652-1699: not found in the Source Data
figs8n_cas3p_control <- runif(8, 0.4, 4.6)         # Figs8!B42:B49, draws 1700-1707
figs8n_cas3p_itgb6cko <- runif(8, 8.8, 19.5)       # Figs8!C42:C49, draws 1708-1715
figs8n_cas3p_cx3cl1cko <- runif(8, 9.2, 21)        # Figs8!D42:D49, draws 1716-1723
figs8n_cas3p_itgb6ckop_cx3cl1 <- runif(8, 1.2, 4.1) # Figs8!E42:E49, draws 1724-1731
invisible(runif(64))                               # draws 1732-1795: not found in the Source Data
figs8l_ki67p_control <- runif(8, 36, 58)           # Figs8!B31:B38, draws 1796-1803
figs8l_ki67p_itgb6cko <- runif(8, 38, 52)          # Figs8!C31:C38, draws 1804-1811
figs8l_ki67p_cx3cl1cko <- runif(8, 39, 56)         # Figs8!D31:D38, draws 1812-1819
figs8l_ki67p_itgb6ckop_cx3cl1 <- runif(8, 40, 50)  # Figs8!E31:E38, draws 1820-1827
invisible(runif(362))                              # draws 1828-2189: not found in the Source Data
figs5b_itgb6p_0w <- runif(8, 0, 3.5)               # Figs5!B3:B10, draws 2190-2197
figs5b_itgb6p_8w <- runif(8, 2, 9)                 # Figs5!C3:C10, draws 2198-2205
figs5b_itgb6p_16w <- runif(8, 9, 28)               # Figs5!D3:D10, draws 2206-2213
figs5b_itgb6p_24w <- runif(8, 9, 58)               # Figs5!E3:E10, draws 2214-2221
invisible(runif(9))                                # draws 2222-2230: not found in the Source Data
figs6f_cx3cl1p_ctl <- runif(8, 19, 32)             # Figs6!B3:B10, draws 2231-2238
figs6f_cx3cl1p_cko <- runif(8, 3.6, 9)             # Figs6!C3:C10, draws 2239-2246
invisible(runif(436))                              # draws 2247-2682: not found in the Source Data
fig3f_ki67p_ctlp_igg <- runif(8, 39, 47)           # Fig3!B60:B67, draws 2683-2690
fig3f_ki67p_ctlp_acd276 <- runif(8, 37, 49)        # Fig3!C60:C67, draws 2691-2698
fig3f_ki67p_ckop_igg <- runif(8, 36, 46)           # Fig3!D60:D67, draws 2699-2706
fig3f_ki67p_ckop_acd276 <- runif(8, 31, 49)        # Fig3!E60:E67, draws 2707-2714
invisible(runif(96))                               # draws 2715-2810: not found in the Source Data
fig3g_cas3_in_tumors_ctlp_igg <- runif(8, 0.4, 4)  # Fig3!B71:B78, draws 2811-2818
fig3g_cas3_in_tumors_ctlp_acd276 <- runif(8, 0.3, 5) # Fig3!C71:C78, draws 2819-2826
fig3g_cas3_in_tumors_ckop_igg <- runif(8, 3, 8)    # Fig3!D71:D78, draws 2827-2834
fig3g_cas3_in_tumors_ckop_acd276 <- runif(8, 7, 20) # Fig3!E71:E78, draws 2835-2842
invisible(runif(97))                               # draws 2843-2939: not found in the Source Data
fig3i_cd8p_gzmbp_ctlp_igg <- runif(8, 0, 11)       # Fig3!I93:I100, draws 2940-2947
fig3i_cd8p_gzmbp_ctlp_acd276 <- runif(8, 1.5, 12.5) # Fig3!J93:J100, draws 2948-2955
fig3i_cd8p_gzmbp_ckop_igg <- runif(8, 5.5, 12.6)   # Fig3!K93:K100, draws 2956-2963
fig3i_cd8p_gzmbp_ckop_acd276 <- runif(8, 45, 80)   # Fig3!L93:L100, draws 2964-2971
fig3i_cd8p_ctlp_igg <- runif(8, 2.1, 5.6)          # Fig3!B93:B100, draws 2972-2979
fig3i_cd8p_ctlp_acd276 <- runif(8, 1.5, 6.5)       # Fig3!C93:C100, draws 2980-2987
fig3i_cd8p_ckop_igg <- runif(8, 9.5, 15.6)         # Fig3!D93:D100, draws 2988-2995
fig3i_cd8p_ckop_acd276 <- runif(8, 11.2, 21.5)     # Fig3!E93:E100, draws 2996-3003
invisible(runif(64))                               # draws 3004-3067: not found in the Source Data
figs5i_lesion_area_ctl <- runif(8, 13.5, 24.6)     # Figs5!B14:B21, draws 3068-3075
figs5i_lesion_area_cko <- runif(8, 8.5, 20.5)      # Figs5!C14:C21, draws 3076-3083
invisible(runif(516))                              # draws 3084-3599: not found in the Source Data
fig6i_cd8p_ctlp_acd276 <- runif(8, 3.5, 12.5)      # Fig6!B49:B56, draws 3600-3607
fig6i_cd8p_aitgb6p_acd276 <- runif(8, 14.5, 27.5)  # Fig6!C49:C56, draws 3608-3615
fig6i_cd8p_acx3cl1p_acd276 <- runif(8, 11.5, 23.6) # Fig6!D49:D56, draws 3616-3623
fig6i_cd8p_acx3cr1p_acd276 <- runif(8, 16.5, 25.5) # Fig6!E49:E56, draws 3624-3631
fig6i_cd8p_aitgb6p_cx3cl1p_acd276 <- runif(8, 2.5, 11.5) # Fig6!F49:F56, draws 3632-3639
fig6j_cd8p_gzmbp_ctlp_acd276 <- runif(8, 7.5, 21)  # Fig6!B60:B67, draws 3640-3647
fig6j_cd8p_gzmbp_aitgb6p_acd276 <- runif(8, 36, 65) # Fig6!C60:C67, draws 3648-3655
fig6j_cd8p_gzmbp_acx3cl1p_acd276 <- runif(8, 29, 55) # Fig6!D60:D67, draws 3656-3663
fig6j_cd8p_gzmbp_acx3cr1p_acd276 <- runif(8, 30, 60) # Fig6!E60:E67, draws 3664-3671
fig6j_cd8p_gzmbp_aitgb6p_cx3cl1p_acd276 <- runif(8, 5.5, 23) # Fig6!F60:F67, draws 3672-3679
invisible(runif(92))                               # draws 3680-3771: not found in the Source Data
fig7h_cd8p_pf4_high <- runif(40, 3.75, 23.21)      # Fig7!B3:B42, draws 3772-3811
fig7h_cd8p_pf4_low <- runif(41, 7.5, 32)           # Fig7!C3:C43, draws 3812-3852
fig7h_cd8p_gzmbp_pf4_high <- runif(40, 5, 52)      # Fig7!F3:F42, draws 3853-3892
fig7h_cd8p_gzmbp_pf4_low <- runif(41, 18, 84)      # Fig7!G3:G43, draws 3893-3933
invisible(runif(567))                              # draws 3934-4500: not found in the Source Data
fig7i_cd8p_pdcd1p_pf4_high <- runif(40, 52, 95)    # Fig7!N3:N42, draws 4501-4540
fig7i_cd8p_pdcd1p_pf4_low <- runif(41, 27.5, 78)   # Fig7!O3:O43, draws 4541-4581
fig7i_cd8p_pf4_high <- runif(40, 3.75, 23.21)      # Fig7!J3:J42, draws 4582-4621
fig7i_cd8p_pf4_low <- runif(41, 7.5, 32)           # Fig7!K3:K43, draws 4622-4662
invisible(runif(8))                                # draws 4663-4670: not found in the Source Data
figs1a_lesion_area_igg <- runif(8, 9, 28)          # Figs1!B3:B10, draws 4671-4678
figs1a_lesion_area_resistant <- runif(11, 17, 31)  # Figs1!C3:C13, draws 4679-4689
figs1a_lesion_area_sensitive <- runif(7, 7, 14)    # Figs1!D3:D9, draws 4690-4696
invisible(runif(2296))                             # draws 4697-6992: not found in the Source Data
fig2k_lesion_area_igg <- runif(8, 15.8, 31)        # Fig2!G47:G54, draws 6993-7000
fig2k_lesion_area_cko <- runif(8, 11.7, 28.3)      # Fig2!H47:H54, draws 7001-7008
fig2k_lesion_area_ckop_acd8 <- runif(8, 18.7, 33.9) # Fig2!I47:I54, draws 7009-7016
fig2k_lesion_area_ckop_acd4 <- runif(8, 12.6, 28.7) # Fig2!J47:J54, draws 7017-7024
invisible(runif(2676))                             # draws 7025-9700: not found in the Source Data
figs1f_cas3p_d13_igg <- runif(6, 1.4, 4.8)         # Figs1!B44:B49, draws 9701-9706
figs1f_cas3p_d13_resistant <- runif(6, 0.96, 6.2)  # Figs1!C44:C49, draws 9707-9712
figs1f_cas3p_d13_sensitive <- runif(6, 6.9, 14.8)  # Figs1!D44:D49, draws 9713-9718
invisible(runif(72))                               # draws 9719-9790: not found in the Source Data
figs1f_cas3p_d27_igg <- runif(6, 0.4, 5.2)         # Figs1!G44:G49, draws 9791-9796
figs1f_cas3p_d27_resistant <- runif(6, 0.96, 5.2)  # Figs1!H44:H49, draws 9797-9802
figs1f_cas3p_d27_sensitive <- runif(6, 7.9, 21)    # Figs1!I44:I49, draws 9803-9808
invisible(runif(54))                               # draws 9809-9862: not found in the Source Data
figs1e_ki67p_d13_igg <- runif(6, 42, 65)           # Figs1!B30:B35, draws 9863-9868
figs1e_ki67p_d13_resistant <- runif(6, 38, 58)     # Figs1!C30:C35, draws 9869-9874
figs1e_ki67p_d13_sensitive <- runif(6, 32, 59)     # Figs1!D30:D35, draws 9875-9880
invisible(runif(18))                               # draws 9881-9898: not found in the Source Data
figs1e_ki67p_d27_igg <- runif(6, 36, 56)           # Figs1!G30:G35, draws 9899-9904
figs1e_ki67p_d27_resistant <- runif(6, 31, 58)     # Figs1!H30:H35, draws 9905-9910
figs1e_ki67p_d27_sensitive <- runif(6, 32, 51)     # Figs1!I30:I35, draws 9911-9916
invisible(runif(96))                               # draws 9917-10012: not found in the Source Data
fig2f_cd8p_ctl <- runif(8, 6, 20)                  # Fig2!G14:G21, draws 10013-10020
fig2f_cd8p_cko <- runif(8, 18, 80)                 # Fig2!H14:H21, draws 10021-10028
invisible(runif(182))                              # draws 10029-10210: not found in the Source Data
fig9d_itgb6p_igg <- runif(8, 9, 36)                # Fig9!B14:B21, draws 10211-10218
fig9d_itgb6p_resistant <- runif(8, 20, 40)         # Fig9!C14:C21, draws 10219-10226
fig9d_itgb6p_sensitive <- runif(8, 2.6, 12)        # Fig9!D14:D21, draws 10227-10234
invisible(runif(24))                               # draws 10235-10258: not found in the Source Data
fig9e_pf4p_igg <- runif(8, 15, 36)                 # Fig9!B25:B32, draws 10259-10266
fig9e_pf4p_resistant <- runif(8, 20, 40)           # Fig9!C25:C32, draws 10267-10274
fig9e_pf4p_sensitive <- runif(8, 2.6, 12)          # Fig9!D25:D32, draws 10275-10282

set.seed(123)
invisible(runif(8466))                             # draws 0-8465: not found in the Source Data
fig2i_cas3_in_stromal_ctl <- runif(8, 0.2, 4)      # Fig2!G36:G43, draws 8466-8473
fig2i_cas3_in_stromal_cko <- runif(8, 0.6, 5)      # Fig2!H36:H43, draws 8474-8481
invisible(runif(263))                              # draws 8482-8744: not found in the Source Data
fig3h_cas3_in_stromal_ctlp_igg <- runif(8, 0.2, 4) # Fig3!B82:B89, draws 8745-8752
fig3h_cas3_in_stromal_ctlp_acd276 <- runif(8, 0.6, 5) # Fig3!C82:C89, draws 8753-8760
fig3h_cas3_in_stromal_ckop_igg <- runif(8, 1.2, 4) # Fig3!D82:D89, draws 8761-8768
fig3h_cas3_in_stromal_ckop_acd276 <- runif(8, 0.8, 5) # Fig3!E82:E89, draws 8769-8776
invisible(runif(24))                               # draws 8777-8800: not found in the Source Data
fig9c_lesion_area_igg <- runif(8, 12, 32)          # Fig9!B3:B10, draws 8801-8808
fig9c_lesion_area_resistant <- runif(8, 15, 32)    # Fig9!C3:C10, draws 8809-8816
fig9c_lesion_area_sensitive <- runif(8, 5, 14)     # Fig9!D3:D10, draws 8817-8824

cat("generated", length(ls(pattern = "^fig")), "group columns\n")
