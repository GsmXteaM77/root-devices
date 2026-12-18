<div align="center">

```text
██████╗  ██████╗  ██████╗ ████████╗
██╔══██╗██╔═══██╗██╔═══██╗╚══██╔══╝
██████╔╝██║   ██║██║   ██║   ██║
██╔══██╗██║   ██║██║   ██║   ██║
██║  ██║╚██████╔╝╚██████╔╝   ██║
╚═╝  ╚═╝ ╚═════╝  ╚═════╝    ╚═╝
```

# 🦉 Root Devices — GSMXTEAM

**Kurasi alat root Android: Magisk, KernelSU, APatch, dan ekosistem modulnya.**

[![Magisk](https://img.shields.io/badge/Magisk-00B39B?style=for-the-badge&logo=android&logoColor=white)](https://github.com/topjohnwu/Magisk)
[![KernelSU](https://img.shields.io/badge/KernelSU-FF8C00?style=for-the-badge&logo=linux&logoColor=white)](https://github.com/tiann/KernelSU)
[![APatch](https://img.shields.io/badge/APatch-607D8B?style=for-the-badge&logo=android&logoColor=white)](https://github.com/bmax121/APatch)
[![LSPosed](https://img.shields.io/badge/LSPosed-2196F3?style=for-the-badge&logo=android&logoColor=white)](https://github.com/LSPosed/LSPosed)

</div>

> ⚠️ **Peringatan:** Root membatalkan garansi di banyak perangkat, membuka celah keamanan, dan salah langkah bisa membuat HP bootloop. Selalu backup, pahami risiko, dan gunakan hanya di perangkat milikmu sendiri untuk belajar dan pengujian etis.

---

## 🔓 Metode Root Utama

| Alat | Cara Kerja | Cocok Untuk |
| :--- | :--- | :--- |
| 🎭 **[Magisk](https://github.com/topjohnwu/Magisk)** | Patch boot image, root systemless, ekosistem modul terbesar | Hampir semua perangkat, pemula sampai lanjut |
| 🌰 **[KernelSU](https://github.com/tiann/KernelSU)** | Root di level kernel (GKI), izin per aplikasi, modul mirip Magisk | Perangkat GKI / kernel 5.10+ |
| 🩹 **[APatch](https://github.com/bmax121/APatch)** | Patch kernel langsung tanpa perlu build kernel sendiri | Perangkat yang tidak didukung KernelSU |


## 🌰 Varian KernelSU

| Alat | Kegunaan |
| :--- | :--- |
| 👾 **[KernelSU Samsung GsmXteaM](https://github.com/GsmXteaM77/KernelSU)** | Port KernelSU terbaru ke fork Samsung (RKP/KDP/DEFEX dipertahankan), rilis [samsung-v2.12](https://github.com/GsmXteaM77/KernelSU/releases/tag/samsung-v2.12), teruji late-load di SM-X115 via DirtyFrag |
| 🚀 **[KernelSU-Next](https://github.com/KernelSU-Next/KernelSU-Next)** | Fork KernelSU tingkat lanjut dengan fitur tambahan dan dukungan lebih luas |
| 📱 **[Samsung_KernelSU_SUSFS](https://github.com/WildKernels/Samsung_KernelSU_SUSFS)** | Kernel Samsung dengan KernelSU + SUSFS |
| 🌌 **[android_kernel_samsung_sm8550](https://github.com/qlenlen/android_kernel_samsung_sm8550)** | Kernel kustom KernelSU untuk Samsung Galaxy S23 series |
| 😈 **[KernelSU diabl0w](https://github.com/diabl0w/KernelSU)** | Fork KernelSU dari diabl0w |

## ⏳ Temporary Root & Eksploit Kernel

Root sementara tanpa unlock bootloader, biasanya hilang setelah reboot. Untuk riset keamanan di perangkat sendiri.

| Alat | Kegunaan |
| :--- | :--- |
| 🧨 **[DirtyFrag](https://github.com/V4bel/dirtyfrag)** | Eksploit kernel DirtyFrag |
| 💥 **[DirtyFrag mitschud](https://github.com/mitschud/DirtyFrag)** | Varian DirtyFrag dari mitschud |
| 👻 **[GhostLock](https://github.com/JoinChang/ghostlock-oneplus)** | Eksploit kernel GhostLock (CVE-2026-43499) untuk perangkat Android |
| 👻 **[GhostLock Amazon](https://github.com/R0rt1z2/GhostLock)** | GhostLock untuk beberapa perangkat Amazon |
| 🌰 **[Sesame](https://github.com/Haoyu-UT/sesame-root)** | Temporary root kernel 5.10–6.12 via GhostLock (CVE-2026-43499) & InfinityCore Timer (CVE-2026-98260), ada workaround Samsung/OPPO |
| 📋 **[awesome-temporary-root](https://github.com/fynks/awesome-temporary-root)** | Kurasi temporary root di bootloader terkunci: loader, perangkat, dan metodenya |
| 🪈 **[DirtyPipeRoot](https://github.com/tiann/DirtyPipeRoot)** | Temporary root memakai DirtyPipe, dari pembuat KernelSU |
| 🐄 **[GetRoot DirtyCow](https://github.com/j0nk0/GetRoot-Android-DirtyCow)** | Temporary root memakai kerentanan DirtyCow klasik |

> ⚠️ Eksploit kernel sangat tergantung versi kernel dan patch keamanan perangkat. Baca dokumentasi tiap repo sebelum mencoba, dan hanya di perangkat milikmu sendiri.

## 🧩 Framework & Modul

| Alat | Kegunaan |
| :--- | :--- |
| 🧩 **[LSPosed](https://github.com/LSPosed/LSPosed)** | Framework hooking modul Xposed di Android modern |
| ⚡ **[ZygiskNext](https://github.com/Dr-TSNG/ZygiskNext)** | Implementasi Zygisk mandiri untuk KernelSU/APatch |
| 🛡️ **[TrickyStore](https://github.com/5ec1cff/TrickyStore)** | Manipulasi key attestation untuk Play Integrity |
| 🪝 **[Frida](https://github.com/frida/frida)** | Hooking runtime untuk analisis aplikasi |
| 🐚 **[Termux](https://github.com/termux/termux-app)** | Terminal Linux di HP untuk scripting dan otomasi |

## 📱 Reverse Engineering Aplikasi Android

| Alat | Kegunaan |
| :--- | :--- |
| 🗂️ **[MT Manager](https://mt2.cn)** | Editor APK langsung di HP: smali, arsc, tanda tangan |
| 🔨 **[Apktool](https://github.com/iBotPeaches/Apktool)** | Decode & rebuild APK |
| ☕ **[JADX](https://github.com/skylot/jadx)** | Decompile DEX ke Java |
| 🧰 **[APKEditor](https://github.com/REAndroid/APKEditor)** | Gabung split APK dan edit dari command line |
| 💉 **[objection](https://github.com/sensepost/objection)** | Eksplorasi aplikasi mobile di atas Frida |

## ✅ Checklist Sebelum Root

1. Backup semua data penting
2. Pastikan bootloader bisa di-unlock dan kamu paham konsekuensinya
3. Siapkan firmware/stock ROM resmi untuk jaga-jaga
4. Baca dokumentasi resmi alat yang dipilih sampai selesai
5. Jangan asal flash file dari sumber tidak jelas

---

## 📝 Changelog

Lihat [CHANGELOG.md](CHANGELOG.md) untuk catatan perubahan, termasuk sinkronisasi tag rilis KernelSU Samsung.

---

<div align="center">

```bash
$ echo "Dengan root datang tanggung jawab besar."
```

**`/* Be ethical hacking, not a criminal. */`** — GSMXTEAM 🦉

</div>
