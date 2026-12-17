# Scyrox S-App

**English** · [Türkçe](#turkce)

An unofficial Windows tray app for Scyrox V6, V6s, V8 and V8s wireless mice. Check your battery and change your mouse settings without opening scyrox.net.

> **Not an official Scyrox app.** It's a free hobby project, provided as is, with no warranty of any kind. Use it at your own risk; the author isn't responsible for any problems it may cause.

## Download

Download `ScyroxSApp-<version>-Setup.exe` from [Releases](https://github.com/0merfguzel/scyrox-s-app/releases/latest) and run it. Works on Windows 10 and 11 (64-bit).

The app isn't code-signed, so Windows may show a "Windows protected your PC" warning. Click **More info → Run anyway**.

## Features

- Detects your mouse model and color automatically.
- **Battery (left click):** shows the battery level on the tray icon, colored from red to green. This is the level the mouse itself reports, in 5% steps. The settings window also shows when it was last charged.
- **Quick settings (right click):** quick access to polling rate, DPI, LOD, sleep time, Motion Sync, angle snapping and ripple control.
- **All settings:** every setting in one window: DPI stages, sensor options, debounce, factory reset and more. Changes are written to the mouse only when you press Apply.
- Uses no resources while idle.
- Can start with Windows and updates itself.
- Available in English, Türkçe, Deutsch, Español, Français, Português, Русский, 简体中文, 日本語 and 한국어.

## Supported mice

| Model | Colors |
|---|---|
| V6 | black, white, blue |
| V6s | black, white, blue, pink |
| V8 | black, white, yellow |
| V8s | black, white, yellow, pink |

## Good to know

- Not affiliated with or endorsed by Scyrox.
- Firmware updates, pairing, button remapping and macros aren't supported. Use scyrox.net for those.
- Found a bug or have an idea? [Open an issue](https://github.com/0merfguzel/scyrox-s-app/issues).

## Running from source

Requires Python 3.10 or newer.

```bash
pip install -r requirements.txt
python -m scyrox_sapp
```

## License

[MIT](LICENSE). The Scyrox name and product images belong to their owners.

---

<a id="turkce"></a>

# Scyrox S-App (Türkçe)

Scyrox V6, V6s, V8 ve V8s kablosuz fareler için resmi olmayan bir Windows tepsi uygulaması. scyrox.net'i açmadan pil durumunu görebilir, fare ayarlarını değiştirebilirsin.

> **Resmi bir Scyrox uygulaması değildir.** Ücretsiz bir hobi projesidir ve olduğu gibi sunulur, hiçbir garantisi yoktur. Kullanım sorumluluğu sana aittir; yazar, uygulamanın yol açabileceği sorunlardan sorumlu tutulamaz.

## İndir

[Releases](https://github.com/0merfguzel/scyrox-s-app/releases/latest) sayfasından `ScyroxSApp-<sürüm>-Setup.exe` dosyasını indirip çalıştır. Windows 10 ve 11'de (64 bit) çalışır.

Uygulama dijital olarak imzalı olmadığı için Windows "Windows bilgisayarınızı korudu" uyarısı gösterebilir. **Ek bilgi → Yine de çalıştır** ile devam edebilirsin.

## Özellikler

- Farenin modelini ve rengini kendisi algılar.
- **Pil (sol tık):** pil seviyesi tepsi ikonunda görünür, rengi kırmızıdan yeşile değişir. Bu, farenin kendi bildirdiği seviyedir ve %5'lik adımlarla gelir. Ayarlar penceresinde son şarj zamanı da yazar.
- **Hızlı ayarlar (sağ tık):** polling rate, DPI, LOD, uyku süresi, Motion Sync, angle snapping ve ripple control ayarlarına hızlı erişim.
- **Tüm ayarlar:** DPI kademeleri, sensör seçenekleri, debounce, fabrika ayarlarına dönüş ve daha fazlası tek pencerede. Değişiklikler sen Uygula'ya basınca fareye yazılır.
- Boştayken hiç kaynak kullanmaz.
- İstersen Windows açılınca başlar, kendini günceller.
- Türkçe, English, Deutsch, Español, Français, Português, Русский, 简体中文, 日本語 ve 한국어 dillerinde.

## Desteklenen fareler

| Model | Renkler |
|---|---|
| V6 | siyah, beyaz, mavi |
| V6s | siyah, beyaz, mavi, pembe |
| V8 | siyah, beyaz, sarı |
| V8s | siyah, beyaz, sarı, pembe |

## Bilmen gerekenler

- Scyrox ile bir bağlantısı yoktur, Scyrox tarafından onaylanmamıştır.
- Firmware güncelleme, eşleştirme, tuş atama ve makrolar desteklenmez; bunlar için scyrox.net'i kullan.
- Bir hata buldun ya da bir fikrin mi var? [Issue aç](https://github.com/0merfguzel/scyrox-s-app/issues).

## Kaynaktan çalıştırma

Python 3.10 veya üstü gerekir.

```bash
pip install -r requirements.txt
python -m scyrox_sapp
```

## Lisans

[MIT](LICENSE). Scyrox adı ve ürün görselleri sahiplerine aittir.
