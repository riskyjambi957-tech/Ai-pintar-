# Robot AI (by RISZZ)
Bubble mengambang -> ketuk -> layar di-scan -> dijawab Gemini di panel mengambang.

## Cara dapat APK
A) Android Studio: buka folder ini, tunggu sync, Build > Build APK(s).
B) Tanpa PC: upload folder ke repo GitHub, tab Actions > Build APK > download artifact.

## Pakai
Isi Gemini API key (gratis di aistudio.google.com/apikey), tekan Mulai bubble, izinkan overlay & rekam layar.
Ketuk bubble = scan. Tahan 1 detik = tutup.

## Login key
Aplikasi terkunci sampai key valid dimasukkan. Buat key baru: `python3 gen_keys.py 10`,
tempel hash-nya ke Keys.kt, bagikan key-nya ke pengguna.
