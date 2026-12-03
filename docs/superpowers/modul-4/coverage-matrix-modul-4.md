# Coverage Matrix Modul 4 — AppCenter Member

Branch: https://github.com/fiko942/appcenter-pkpl/tree/testing

GitHub Issue: https://github.com/fiko942/appcenter-pkpl/issues/2

Metode: Statement Testing dan Branch Testing. Coverage dihitung terhadap statement/branch inventory unit terpilih, bukan seluruh MemberController.

| Fitur | Unit | Test Case | Statement IDs | Branch IDs | Hasil | Commit | Evidence |
|---|---|---|---|---|---|---|---|
| Login Member | MemberController.processLogin | WB-LOGIN-01 | S-LOGIN-01..05 | B-LOGIN-01..05 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/0a22b0ceed41166a626408fb13c541db0de1948c | Bukti/WB-LOGIN-01.log |
| Login Member | MemberController.processLogin | WB-LOGIN-02 | S-LOGIN-01..05 | B-LOGIN-01..05 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/6c54f63233a3f424c7c699b869321364c4ddce24 | Bukti/WB-LOGIN-02.log |
| Login Member | MemberController.processLogin | WB-LOGIN-03 | S-LOGIN-01..05 | B-LOGIN-01..05 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/f6f4b233bee6d8d36c76857d25319382f48a1558 | Bukti/WB-LOGIN-03.log |
| Login Member | MemberController.processLogin | WB-LOGIN-04 | S-LOGIN-01..05 | B-LOGIN-01..05 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/7758f60b7e65d88715c6fa0cd285a6e1ff4aec8f | Bukti/WB-LOGIN-04.log |
| Login Member | MemberController.processLogin | WB-LOGIN-05 | S-LOGIN-01..05 | B-LOGIN-01..05 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/72cc63adbd47ef6966af6669fc120c094217e018 | Bukti/WB-LOGIN-05.log |
| Register Member | MemberController.processRegister | WB-REG-01 | S-REG-01..05 | B-REG-01..04 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/12940c617c0b19b3bdaebcf3001407a2087ade13 | Bukti/WB-REG-01.log |
| Register Member | MemberController.processRegister | WB-REG-02 | S-REG-01..05 | B-REG-01..04 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/3b4ca05f9ba10e01fca24f4ba9cfe265cc392c74 | Bukti/WB-REG-02.log |
| Register Member | MemberController.processRegister | WB-REG-03 | S-REG-01..05 | B-REG-01..04 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/98deb3b6ab43dd4da976b100c1a050d8af5278a8 | Bukti/WB-REG-03.log |
| Register Member | MemberController.processRegister | WB-REG-04 | S-REG-01..05 | B-REG-01..04 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/0f8a87b9d862b28abbf50c327ca9ca1d97679d98 | Bukti/WB-REG-04.log |
| Forgot Password | apiSendForgotPasswordOtp + apiResetPassword | WB-FORGOT-01 | S-FORGOT-01..06 | B-FORGOT-01..04 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/7659d69095023e4077a5150c00ebef5c69f0bd1f | Bukti/WB-FORGOT-01.log |
| Forgot Password | apiSendForgotPasswordOtp + apiResetPassword | WB-FORGOT-02 | S-FORGOT-01..06 | B-FORGOT-01..04 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/9c687fd36033963a19645e91081fcf3df9ba7575 | Bukti/WB-FORGOT-02.log |
| Forgot Password | apiSendForgotPasswordOtp + apiResetPassword | WB-FORGOT-03 | S-FORGOT-01..06 | B-FORGOT-01..04 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/b1fd6bbce216bc374be7e3dc55816e0d3f02a57a | Bukti/WB-FORGOT-03.log |
| Forgot Password | apiSendForgotPasswordOtp + apiResetPassword | WB-FORGOT-04 | S-FORGOT-01..06 | B-FORGOT-01..04 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/fdd987959dd7863bfddcf983e206474c8821d604 | Bukti/WB-FORGOT-04.log |
| Order & Checkout Produk | MemberController.processCreateOrder | WB-ORDER-01 | S-ORDER-01..05 | B-ORDER-01..04 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/4b284d326d2d7f2b71707b5532dfafd8b12c8935 | Bukti/WB-ORDER-01.log |
| Order & Checkout Produk | MemberController.processCreateOrder | WB-ORDER-02 | S-ORDER-01..05 | B-ORDER-01..04 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/b01b1dd8beb30dd02b7b33d173f0e82f9003c0ed | Bukti/WB-ORDER-02.log |
| Order & Checkout Produk | MemberController.processCreateOrder | WB-ORDER-03 | S-ORDER-01..05 | B-ORDER-01..04 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/6114bcbaf9f6a5342299e317b06d92619953bed2 | Bukti/WB-ORDER-03.log |
| Order & Checkout Produk | MemberController.processCreateOrder | WB-ORDER-04 | S-ORDER-01..05 | B-ORDER-01..04 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/b2b22221f4519e80c250697da465b31ce27237ac | Bukti/WB-ORDER-04.log |
| Manajemen Lisensi & Rebind HWID | MemberController.apiUpdateMachineId | WB-LIC-01 | S-LIC-01..05 | B-LIC-01..05 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/06a602b84ff7499ecaead81c8fec7fb374464a1f | Bukti/WB-LIC-01.log |
| Manajemen Lisensi & Rebind HWID | MemberController.apiUpdateMachineId | WB-LIC-02 | S-LIC-01..05 | B-LIC-01..05 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/52ad91e55d2651de651fd668bf16802a3cf1cf33 | Bukti/WB-LIC-02.log |
| Manajemen Lisensi & Rebind HWID | MemberController.apiUpdateMachineId | WB-LIC-03 | S-LIC-01..05 | B-LIC-01..05 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/0153b6cbdf3bd07b6f5fda807b1d341b93632c59 | Bukti/WB-LIC-03.log |
| Manajemen Lisensi & Rebind HWID | MemberController.apiUpdateMachineId | WB-LIC-04 | S-LIC-01..05 | B-LIC-01..05 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/9f6f43fd5efdd37ff3d40acc57f384c8621b67aa | Bukti/WB-LIC-04.log |
| Manajemen Lisensi & Rebind HWID | MemberController.apiUpdateMachineId | WB-LIC-05 | S-LIC-01..05 | B-LIC-01..05 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/0afa65df3bea426d2c81ba663b3ce200b597ff51 | Bukti/WB-LIC-05.log |
| Software Download Center | MemberController.apiGetDownloads | WB-DL-01 | S-DL-01..05 | B-DL-01..03 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/8ed3270cc471fc41354d6ffadbf85d9e84e9855b | Bukti/WB-DL-01.log |
| Software Download Center | MemberController.apiGetDownloads | WB-DL-02 | S-DL-01..05 | B-DL-01..03 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/1bbc366b527e6930bed9386621c2e5039f5a870c | Bukti/WB-DL-02.log |
| Software Download Center | MemberController.apiGetDownloads | WB-DL-03 | S-DL-01..05 | B-DL-01..03 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/5f7782bbe112d6cf596a9dc328b3899872bd0ff2 | Bukti/WB-DL-03.log |
| Portal Afiliasi & Payout | MemberController.apiUpdateAffiliatePayout | WB-AFF-01 | S-AFF-01..04 | B-AFF-01..04 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/ca5689b088f72fec41ce942a14fb72c21680c52b | Bukti/WB-AFF-01.log |
| Portal Afiliasi & Payout | MemberController.apiUpdateAffiliatePayout | WB-AFF-02 | S-AFF-01..04 | B-AFF-01..04 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/a2518cabaeae116784d5e078e3ed933320732c6d | Bukti/WB-AFF-02.log |
| Portal Afiliasi & Payout | MemberController.apiUpdateAffiliatePayout | WB-AFF-03 | S-AFF-01..04 | B-AFF-01..04 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/3d50cf7872a2bfbd872c1dc0a1857d49d6f8b4ec | Bukti/WB-AFF-03.log |
| Portal Afiliasi & Payout | MemberController.apiUpdateAffiliatePayout | WB-AFF-04 | S-AFF-01..04 | B-AFF-01..04 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/8cf2451eb0a84a2d381afddf14e44c9b8c49518c | Bukti/WB-AFF-04.log |
| Manajemen Profil Pengguna | apiGetProfile + apiUpdateProfile | WB-PROFIL-01 | S-PROFIL-01..05 | B-PROFIL-01..03 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/80908caf58e9d55f2da821e01a800e9a16296aae | Bukti/WB-PROFIL-01.log |
| Manajemen Profil Pengguna | apiGetProfile + apiUpdateProfile | WB-PROFIL-02 | S-PROFIL-01..05 | B-PROFIL-01..03 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/a74808fb486d7b45d5b226914c9eaaf2d6a7d693 | Bukti/WB-PROFIL-02.log |
| Manajemen Profil Pengguna | apiGetProfile + apiUpdateProfile | WB-PROFIL-03 | S-PROFIL-01..05 | B-PROFIL-01..03 | PASS | https://github.com/fiko942/appcenter-pkpl/commit/073632adc28155545e7daf0e053d0ba56b89cbfb | Bukti/WB-PROFIL-03.log |

Ringkasan: 32 test case, masing-masing satu commit pada branch testing.
