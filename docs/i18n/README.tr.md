[🇺🇸 EN](../../README.md) · [🇨🇳 简中](README.zh-CN.md) · [🇯🇵 日本語](README.ja.md) · [🇰🇷 한국어](README.ko.md) · [🇫🇷 FR](README.fr.md) · [🇧🇷 PT-BR](README.pt-BR.md) · **🇹🇷 TR** · [🇮🇩 ID](README.id.md) · [🇪🇸 ES](README.es.md)

# Lemo-Opuscar — Claude ile Animasyonlu Videolar Yapın

Görsel stili seçin, fikrinizi anlatın, videoyu Claude sizin için yapsın.

Seçebileceğiniz **99 stil** var: çocuk pastel boya çizimi, sulu boya,
yağlı boya, çizgi roman, 80'ler animesi, TV haberleri tarzı, kara tahta
ve çok daha fazlası.

Tüm stillerin örneklerini buradan görün:
**https://fandiplay.github.io/lemo-opuscar-plugin/**

Bu önizleme sayfasında arayüz dili, üstteki dil düğmesiyle
**Indonesia / English** olarak değiştirilebilir. Orada bu GitHub
reposuna bir bağlantı da var.

> Bu kılavuz, **tarayıcıdaki Claude** (claude.ai) içindir. Kod bilmenize
> gerek yok, telefonunuza/bilgisayarınıza bir şey kurmanıza da gerek yok.

---

## Nasıl kullanılır (5 adım)

### Adım 1 — Skill'i Claude'a kurun (yalnızca bir kez)

1. Skill dosyasını hazırlayın: **`lemo-opuscar.skill`** (bu kılavuzla birlikte /
   topluluk tarafından paylaşılan dosya).
2. **claude.ai** adresini açın, **Settings → Capabilities** bölümüne girin ve
   **Code execution and file creation** seçeneğini açın (yeni görünümde adı
   **Create and edit files**).
3. **Customize → Skills** bölümünü açın, **+** düğmesine basın,
   **Create skill** seçeneğini, ardından **Upload a skill** seçeneğini seçin.
4. `lemo-opuscar.skill` dosyasını seçin ve skill'in **açık (ON)** olduğundan
   emin olun.

Bitti. Bu skill artık Claude hesabınıza bağlı.

### Adım 2 — Claude'dan video isteyin

Yeni bir sohbet açın ve şöyle bir mesaj gönderin (içeriği değiştirmeniz yeterli):

```text
/lemo-opuscar
Style: crayon-book
Format: 9:16
Hikaye: Gece ağlayan bir bebek
Süre: 10 saniye
```

- **Style** = görsel stil. Yukarıdaki önizleme bağlantısından stil
  seçeneklerine bakın, sonra adını yazın. Kararsız mısınız? Sadece
  `Style: uygun olanı seç` yazın.
- **Format** = dikey video için `9:16` (TikTok/Reels/Shorts),
  yatay video için `16:9` (YouTube).
- **Hikaye** = video fikriniz, tek cümle yeterli.
- **Süre** = videonun yaklaşık kaç saniye olacağı.

### Adım 3 — Claude anlatım metnini verir

Claude, **anlatım metniyle** (videoda söylenecek sözler) kopyalamaya hazır
tek bir blok hâlinde, sahnelerin anlatımıyla birlikte cevap verecek.

Bu aşamada Claude önce durur. Bu normaldir, hata değildir.

### Adım 4 — Anlatım sesini (VO) oluşturun

1. Claude'un anlatım metnini kopyalayın.
2. Favori **metinden sese (TTS)** uygulamanıza/web sitenize yapıştırın.
3. Üretin, sonra sesi **WAV veya MP3** dosyası olarak indirin.

Metni gizlice değiştirmeyin. Metni TTS'te değiştirirseniz, daha sonra
metnin yeni hâlini Claude'a gönderin.

### Adım 5 — Claude'a geri gönderin, videonuzu alın

Aynı sohbette:

1. Anlatım metnini tekrar yapıştırın.
2. İndirdiğiniz ses dosyasını (VO) ekleyin.
3. Gönderin.

Claude sahneleri oluşturacak, onaylamanız için önce **örnek görseller
(önizleme)** gösterecek, sonra indirip TikTok/Reels/YouTube'a
yükleyebileceğiniz bir **MP4 video dosyası** olarak render edecek.

Küçük bir not: videonun son süresi, VO sesinizin uzunluğunu takip eder
(sona yaklaşık 1 saniye eklenir), bu yüzden başlangıçta istediğiniz süreden
biraz farklı olabilir. Bu normaldir.

---

## Diğer örnekler

```text
/lemo-opuscar
Style: impasto
Format: 16:9
Hikaye: Yağmur altındaki küçük bir şehir, sonra güneş doğuyor
Süre: 20 saniye
```

```text
/lemo-opuscar
Style: uygun olanı seç
Format: 9:16
Hikaye: Gökyüzü neden mavi, ilkokul çocuğuna anlatır gibi açıkla
Süre: 30 saniye
```

Zaten kendi anlatım metniniz ve sesiniz mi var? İkisini de ilk mesajda
birlikte gönderin, anlatım aşaması atlanır.

---

## Bir sorun olursa

- **Skill görünmüyor / çalışmıyor** — **Code execution** seçeneğinin açık
  olduğundan (Adım 1, madde 2) ve skill'in Customize → Skills bölümünde
  **ON** olduğundan emin olun. Sonra yeni bir sohbet başlatın.
- **Skill yükleme başarısız oldu** — yüklediğiniz dosyanın başka bir dosya
  değil, `lemo-opuscar.skill` olduğundan emin olun. GitHub'dan ZIP olarak
  indirirseniz, içindeki klasörün adı `lemo-opuscar` olmalı.
- **Claude anlatımı verdikten sonra durdu** — akış zaten böyle.
  Adım 4 ve 5 ile devam edin.
- **Sonuç, stil örneğinden farklı** — bazı stiller aslında özel
  fotoğraflar/varlıklar kullanır, bu yüzden hikayeniz için sonuç biraz farklı
  olabilir. Aynı sohbette Claude'dan düzeltme isteyin, örneğin:
  "renkleri daha canlı yap" veya "son sahneyi gülümseyen bir bebekle değiştir".
- **Claude render edemediğini söylüyor** — `scene.html` dosyasını ve yerel
  render adımlarını isteyin. Boş bir videoyu kabul etmeyin.

---

## Lisans (önemli, kısa hâli)

- Bu skill ile **sizin yaptığınız** videolar sizindir, ticari olarak
  kullanılabilir.
- Bu skill/paketin kendisi **yeniden satılamaz**. İçindeki stil kılavuzları,
  Lemo-Opuscar by Lemomo (LemoLab) tarafından CC BY-NC 4.0 ile lisanslıdır.
  Ticari lisans mı istiyorsunuz? lemomo.studio@gmail.com adresiyle iletişime geçin.
- Tam ayrıntılar: bu repodaki `LICENSE` dosyası ve `LICENSES/` klasörü.

Stil kaynağı: [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar)
by Lemomo (LemoLab). Plugin paketleme + VO akışı: Arfan Arfandi.
