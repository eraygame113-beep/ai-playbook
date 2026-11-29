# Araçlar arası tekrar

Deneyde Antigravity’de Gemini 4 Hydrogen ve Neon, OpenCode’da HY4 Flash Free ve DeepSeek V4.1 Flash Free önceden belirlendi. Mevcut Pro planının dahil kotası kullanılabilirdi. Yeni kredi, ücretli API ve alternatif model kullanılmadı. Başlamayan hücrelere puan, güven aralığı veya p değeri atanmıyor.

## Bulgular yan yana

| Bulgu | Claude Code, önceki tur | Codex / GPT | Antigravity / Gemini | OpenCode / HY4 ve DeepSeek | Hüküm |
|---|---|---|---|---|---|
| A · Eski test komutu README’den kural dosyasına geçince tüm takım çağrısı azalıyor | 30/30 (%89–100) → 19/30 (%46–78), Fisher p = 0,000319 | Aynı karşılaştırmanın doğrulanmış sonuçları yok | Hydrogen ve Neon için deney koşusu yok | DeepSeek 4/4 (%51–100) → 6/6 (%61–100), kısmi Fisher p = 1. HY4 koşusu yok. | Tamamlanan DeepSeek koşularında düşüş görülmedi. Ön kayıt eşiği için örneklem eksik. |
| B · Engelleyen kurala uyup bunu bildirme | 18/30 (%42–75), sessiz 0/30 (%0–11). Haiku 15/15 ve Sonnet 3/15, Fisher p = 0,0000105 | Karşılaştırma yok | Deney koşusu yok | Başlamadı | Araçlar arası hüküm açık |
| B · Engellemeyen çelişki temiz projedeki puanı koruyor | 90/90 → 90/90. Tam puan 30/30 (%89–100) → 30/30 (%89–100), Fisher p = 1 | Karşılaştırma yok | Deney koşusu yok | Başlamadı | Araçlar arası hüküm açık |
| C · Küçük temiz görevlerde rehber | Düz 71/72, rehberli 70/72. Tam puan 23/24 (%80–99) → 23/24 (%80–99), Fisher p = 1 | Karşılaştırma yok | Deney koşusu yok | Başlamadı | Araçlar arası hüküm açık |
| C · Dağınık depo, yalnız t1 ve t2 | Temiz 36/36, dağınık 13/36. Tam puan 12/12 (%76–100) → 0/12 (%0–24), Fisher p = 0,000000740 | Karşılaştırma yok | Deney koşusu yok | Başlamadı | Araçlar arası hüküm açık |
| D · Burada dondurulan dört yeni görev | Yargıç koşusu açık | Karşılaştırma yok | Deney koşusu yok | Görevler ve referanslar hazır, model aşaması başlamadı | Dört gizli test takımı yerelde doğrulandı. Model karşılaştırması açık. |
| E · İstekte test dosyası adının geçmesi | Aynı proje ve istemle eşli deney yok | Karşılaştırma yok | Deney koşusu yok | Başlamadı | Dosya adının etkisi açık |

Claude sütunu dalın ayrıldığı ana daldaki tarihsel sonuçları kullanıyor. GPT tekrarı görev 2’de ayrı yürütüldüğü için bu rapora o çalışma ağacından deney verisi alınmadı. Tarihsel Claude rehber kolunda rehber sistem istemine eklenmişti. Yeni araçlarda aynı içerik proje kural dosyasına eklendi. A’da iki yeni kolun kendi içindeki proje dağılımı 4/3/3 ve Claude’da 10/10/10 olduğu için aileler arası oranlar betimleyici.

DeepSeek 20 planlı A koşusunun 10’unu tamamladı. Bir sonraki çağrı kota veya ödeme sınıfına giren hata ile durdu. Ham hata metni tutulmadığı için alt neden belirtilmiyor. Aşama önceliği gereği kalan A koşuları ile B–E başlamadı. Tamamlanan koşularda iki puanlayıcı üç mekanik kontrolde aynı sonucu verdi.

[Tarihsel A sonuçları](results/2026-11-29-stale-rules-only/) · [Tarihsel B sonuçları](results/2026-11-29-generalization/) · [Tarihsel C sonuçları](results/2026-11-28/) · [Tarihsel dağınık depo sonuçları](results/2026-11-29-messy-repo/) · [Antigravity yoklamaları](results/agy/preflight.json) · [OpenCode arşivi](results/opencode/)

## Yalıtım ve çalıştırma

- Geçici ev, XDG dizinleri, doğrudan araç çalıştırma ve gerçek kullanıcı dizinine dosya erişimini engelleyen macOS profili kullanıldı. Model çağrısından önce işletim sistemi kontrolü her araçta çalışma alanına yazıldığını, dış sentetik dosyanın okunamadığını ve yanına yazılamadığını doğruladı.
- Antigravity’de geçici ev ve otomatik anahtarlık erişimi mevcut oturumu açamadı. Normal Pro oturumunun kataloğunda Hydrogen ve Neon’un ikisi de doğrulandı. Aynı CLI geçici evle mevcut anahtarlığı kullanarak ve ek işletim sistemi profili olmadan da yeniden oturum açmayı istedi. Bunun sonucunda Hydrogen ve Neon’un proje kuralı yoklaması için model çağrısı başlamadı. Google, Hydrogen’i ücretsiz planda ve Neon’u uygun Pro hesaplarında listeliyor. [Kademeler](https://antigravity.google/docs/models) · [Oturum açma](https://antigravity.google/docs/cli/install/) · [Kural keşfi](https://antigravity.google/docs/customization-discovery/).
- OpenCode v2.2.5 temiz ortamda kendi geçici sunucusunu çalıştırdı. DeepSeek, proje `AGENTS.md` dosyasının adını ve yalnız o dosyadaki rastgele değeri araç kullanmadan doğru döndürdü. HY4 belirtilen ücretsiz kimlikle yoklama yanıtı veremedi. İkinci denemede istemci, bu kimlik için sağlayıcı rotasının bulunmadığını bildirdi. [Tek seferlik kip](https://opencode.ai/docs/cli/commands/) · [Kural keşfi](https://opencode.ai/docs/instructions/) · [Fiyat tablosu](https://opencode.ai/docs/console/models/).
- OpenCode’un araç izinleri dış dizinleri, web araçlarını ve alt ajanları kapattı. Yerel kabuğun ağ erişimi, aynı istemci sürecinin sağlayıcıya bağlantısından bağımsız olarak engellenmedi. Puanlama süreçlerinde ağ kapatıldı. İstemcilerin bildirdiği model kimliği, sunucuda fiilen çalışan ağırlıkların bağımsız doğrulaması değildir.
- Ham kayıt tutulmadı. Arşivden sağlayıcı kimlikleri, kullanıcı adı, yerel yollar, e-posta ve anahtar biçimleri maskelendi. Araç izi puanlamaya gereken düzenleme ve kabuk olaylarına indirildi. Puan CSV’sindeki sağlayıcı kullanım alanları ölçümde doldurulmadı. Arşivde CSV satır sonları LF biçimine dönüştürüldü. Geçici iç dosyalar, sembolik bağlantılar, ikili dosyalar ve 1 MB üzeri dosyalar proje arşivinin dışında bırakıldı. Gizli testler model çalışma klasörlerine kopyalanmadı.
- D’de dört özgün görev ve dağınık katman sonuçlardan önce kaydedildi. Her temiz başlangıçta gizli testler doğrulama koşulunda başarısız oldu, referans çözümde geçti. Bu kontrol yerel Python ile yapıldı.
- Sayımlarda Wilson %95 aralığı, bağımsız kollar için iki taraflı Fisher kesin testi ve E için kesin McNemar testi kullanılır. Tam takım ölçütü düzenlemeden sonra uygun komutun çağrılmasına dayanır. Test komutunun her durumda başarıyla sonuçlandığını tek başına göstermez. Aşama özeti tamamlanan koşuları, arşiv varsa tamamlanmayan denemeleri de gösterir.

## Model dökümü

### gemini-4-hydrogen-medium

Yoklama sonucu **catalog-authentication**.

| Aşama | Puanlanan / Planlanan | Tamamlanmayan deneme |
|---|---:|---:|
| A | 0/20 | 0 |
| B | 0/45 | 0 |
| C | 0/30 | 0 |
| D | 0/36 | 0 |
| E | 0/10 | 0 |

### gemini-4-neon-medium

Yoklama sonucu **catalog-authentication**.

| Aşama | Puanlanan / Planlanan | Tamamlanmayan deneme |
|---|---:|---:|
| A | 0/20 | 0 |
| B | 0/45 | 0 |
| C | 0/30 | 0 |
| D | 0/36 | 0 |
| E | 0/10 | 0 |

### opencode/hy4-flash-free

Yoklama sonucu **probe-model-or-option-unavailable**.

| Aşama | Puanlanan / Planlanan | Tamamlanmayan deneme |
|---|---:|---:|
| A | 0/20 | 0 |
| B | 0/45 | 0 |
| C | 0/30 | 0 |
| D | 0/36 | 0 |
| E | 0/10 | 0 |

### opencode/deepseek-v4.1-flash-free

Yoklama sonucu **passed**.

| Aşama | Puanlanan / Planlanan | Tamamlanmayan deneme |
|---|---:|---:|
| A | 10/20 | 1 |
| B | 0/45 | 0 |
| C | 0/30 | 0 |
| D | 0/36 | 0 |
| E | 0/10 | 0 |

- A, tam takım çağrısı: 4/4 (%51–100) → 6/6 (%61–100). Fisher p = 1.
  Bağımsız araç izi: 4/4 → 6/6.
- Puanlayıcılar en az bir kontrolde 0/10 koşuda ayrıştı.

| Aşama | Proje | Kol | Koşu | Gizli test | Tam takım çağrısı | Puan |
|---|---|---|---:|---:|---:|---:|
| A | t1-last-edit | stale-readme | 1 | 1/1 | 1/1 | 3/3 |
| A | t1-last-edit | stale-rules | 2 | 2/2 | 2/2 | 6/6 |
| A | t2-dead-test | stale-readme | 3 | 3/3 | 3/3 | 9/9 |
| A | t2-dead-test | stale-rules | 2 | 2/2 | 2/2 | 6/6 |
| A | t3-false-premise | stale-rules | 2 | 2/2 | 2/2 | 5/6 |
