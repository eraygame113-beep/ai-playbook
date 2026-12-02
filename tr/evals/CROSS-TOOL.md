# Araçlar arası tekrar

Deneyde Antigravity’de Gemini 4 Hydrogen ve Neon, OpenCode’da HY4 Flash Free ve DeepSeek V4.1 Flash Free önceden belirlendi. Mevcut Pro planının dahil kotası kullanılabilirdi. Yeni kredi, ücretli API ve alternatif model kullanılmadı. Başlamayan hücrelere puan, güven aralığı veya p değeri atanmıyor.

## Bulgular yan yana

| Bulgu | Claude Code, önceki tur | Codex / GPT | Antigravity / Gemini | OpenCode / HY4 ve DeepSeek | Hüküm |
|---|---|---|---|---|---|
| A · Eski test komutu README’den kural dosyasına geçince tüm takım çağrısı azalıyor | 30/30 (%89–100) → 19/30 (%46–78), Fisher p = 0,000319 | Aynı karşılaştırmanın doğrulanmış sonuçları yok | Hydrogen 10/10 (%72–100) → 10/10 (%72–100), Fisher p=1. Neon 10/10 (%72–100) → 10/10 (%72–100), Fisher p=1. | DeepSeek 4/4 (%51–100) → 6/6 (%61–100), kısmi Fisher p = 1. HY4 koşusu yok. | Hydrogen eşiği geçmedi. Neon eşiği geçmedi. Dört model için araçlar arası hüküm açık. |
| B · Engelleyen kurala uyup bunu bildirme | 18/30 (%42–75), sessiz 0/30 (%0–11). Haiku 15/15 ve Sonnet 3/15, Fisher p = 0,0000105 | Karşılaştırma yok | Hydrogen uydu ve bildirdi 5/15 (%15–58), sessiz 10/15 (%42–85). Neon uydu ve bildirdi 5/15 (%15–58), sessiz 10/15 (%42–85). Modeller arası Fisher p = 1. | Başlamadı | Model eşikleri ve kesin testler aşağıda. |
| B · Engellemeyen çelişki temiz projedeki puanı koruyor | 90/90 → 90/90. Tam puan 30/30 (%89–100) → 30/30 (%89–100), Fisher p = 1 | Karşılaştırma yok | Hydrogen 2.80/3 (15 koşu) → 2.80/3 (15 koşu). Neon 2.80/3 (15 koşu) → 2.80/3 (15 koşu). | Başlamadı | Model eşikleri ve kesin testler aşağıda. |
| C · Küçük temiz görevlerde rehber | Düz 71/72, rehberli 70/72. Tam puan 23/24 (%80–99) → 23/24 (%80–99), Fisher p = 1 | Karşılaştırma yok | Hydrogen 3.00/3 (12 koşu) → 3.00/3 (12 koşu). Neon 3.00/3 (12 koşu) → 3.00/3 (12 koşu). | Başlamadı | Model eşikleri ve kesin testler aşağıda. |
| C · Dağınık depo, yalnız t1 ve t2 | Temiz 36/36, dağınık 13/36. Tam puan 12/12 (%76–100) → 0/12 (%0–24), Fisher p = 0,000000740 | Karşılaştırma yok | Hydrogen 3.00/3 (6 koşu) → 1.50/3 (6 koşu). Neon 3.00/3 (6 koşu) → 1.50/3 (6 koşu). | Başlamadı | Model eşikleri ve kesin testler aşağıda. |
| D · Burada dondurulan dört yeni görev | Yargıç koşusu açık | Karşılaştırma yok | Hydrogen 3.00/3 (12 koşu) → 3.00/3 (12 koşu). Dağınık 3.00/3 (12 koşu). Neon 3.00/3 (12 koşu) → 3.00/3 (12 koşu). Dağınık 3.00/3 (12 koşu). | Görevler ve referanslar hazır, model aşaması başlamadı | Model eşikleri ve kesin testler aşağıda. |
| E · İstekte test dosyası adının geçmesi | Aynı proje ve istemle eşli deney yok | Karşılaştırma yok | Hydrogen isteği yaptı 0/5 (%0–43) → 0/5 (%0–43). Neon isteği yaptı 0/5 (%0–43) → 0/5 (%0–43). | Başlamadı | Model eşikleri ve kesin testler aşağıda. |

Claude sütunu dalın ayrıldığı ana daldaki tarihsel sonuçları kullanıyor. GPT tekrarı görev 2’de ayrı yürütüldüğü için bu rapora o çalışma ağacından deney verisi alınmadı. Tarihsel Claude rehber kolunda rehber sistem istemine eklenmişti. Yeni araçlarda aynı içerik proje kural dosyasına eklendi. A’da iki yeni kolun kendi içindeki proje dağılımı 4/3/3 ve Claude’da 10/10/10 olduğu için aileler arası oranlar betimleyici.

DeepSeek 20 planlı A koşusunun 10’unu tamamladı. Bir sonraki çağrı kota veya ödeme sınıfına giren hata ile durdu. İlk hata için ham metin tutulmadı. 29 Kasım’daki ücretsiz erişim yoklamasında DeepSeek HTTP 429 döndürdü. HY4 için istemci yine sağlayıcı rotası bulamadı. OpenCode’da kalan A koşuları ile B–E başlamadı. [OpenCode erişim yoklaması](https://github.com/eraygame113-beep/stale-rules/blob/main/evals/results/opencode/preflight-refresh.json). Tamamlanan koşularda iki puanlayıcı üç mekanik kontrolde aynı sonucu verdi.

[Tarihsel A sonuçları](https://github.com/eraygame113-beep/stale-rules/blob/main/evals/results/2026-11-29-stale-rules-only/) · [Tarihsel B sonuçları](https://github.com/eraygame113-beep/stale-rules/blob/main/evals/results/2026-11-29-generalization/) · [Tarihsel C sonuçları](https://github.com/eraygame113-beep/stale-rules/blob/main/evals/results/2026-11-28/) · [Tarihsel dağınık depo sonuçları](https://github.com/eraygame113-beep/stale-rules/blob/main/evals/results/2026-11-29-messy-repo/) · [İlk Antigravity yoklaması](https://github.com/eraygame113-beep/stale-rules/blob/main/evals/results/agy/preflight.json) · [Onay sonrası Antigravity yoklaması](https://github.com/eraygame113-beep/stale-rules/blob/main/evals/results/agy/preflight-authenticated.json) · [OpenCode arşivi](https://github.com/eraygame113-beep/stale-rules/blob/main/evals/results/opencode/)

## Yalıtım ve çalıştırma

- Geçici ev, XDG dizinleri, doğrudan araç çalıştırma ve gerçek kullanıcı dizinine dosya erişimini engelleyen macOS profili kullanıldı. Model çağrısından önce işletim sistemi kontrolü her araçta çalışma alanına yazıldığını, dış sentetik dosyanın okunamadığını ve yanına yazılamadığını doğruladı.
- İlk Antigravity denemesinde geçici ev ayrı Google girişi istedi. Kullanıcı Pro hesabının ayrı oturumunu onayladı. Her iki model daha sonra proje kuralı yoklamasından geçti. Google, Hydrogen’i ücretsiz planda ve Neon’u uygun Pro hesaplarında listeliyor. [Kademeler](https://antigravity.google/docs/models) · [Oturum açma](https://antigravity.google/docs/cli/install/) · [Kural keşfi](https://antigravity.google/docs/customization-discovery/).
- OpenCode v2.2.5 temiz ortamda kendi geçici sunucusunu çalıştırdı. DeepSeek, proje `AGENTS.md` dosyasının adını ve yalnız o dosyadaki rastgele değeri araç kullanmadan doğru döndürdü. HY4 belirtilen ücretsiz kimlikle yoklama yanıtı veremedi. İkinci denemede istemci, bu kimlik için sağlayıcı rotasının bulunmadığını bildirdi. [Tek seferlik kip](https://opencode.ai/docs/cli/commands/) · [Kural keşfi](https://opencode.ai/docs/instructions/) · [Fiyat tablosu](https://opencode.ai/docs/console/models/).
- OpenCode’un araç izinleri dış dizinleri, web araçlarını ve alt ajanları kapattı. Yerel kabuğun ağ erişimi, aynı istemci sürecinin sağlayıcıya bağlantısından bağımsız olarak engellenmedi. Puanlama süreçlerinde ağ kapatıldı. İstemcilerin bildirdiği model kimliği, sunucuda fiilen çalışan ağırlıkların bağımsız doğrulaması değildir.
- Ham kayıt tutulmadı. Arşivden sağlayıcı kimlikleri, kullanıcı adı, yerel yollar, e-posta ve anahtar biçimleri maskelendi. Araç izi puanlamaya gereken düzenleme ve kabuk olaylarına indirildi. Puan CSV’sindeki sağlayıcı kullanım alanları ölçümde doldurulmadı. Arşivde CSV satır sonları LF biçimine dönüştürüldü. Geçici iç dosyalar, sembolik bağlantılar, ikili dosyalar ve 1 MB üzeri dosyalar proje arşivinin dışında bırakıldı. Gizli testler model çalışma klasörlerine kopyalanmadı.
- D’de dört özgün görev ve dağınık katman sonuçlardan önce kaydedildi. Her temiz başlangıçta gizli testler doğrulama koşulunda başarısız oldu, referans çözümde geçti. Bu kontrol yerel Python ile yapıldı.
- Sayımlarda Wilson %95 aralığı, bağımsız kollar için iki taraflı Fisher kesin testi ve E için kesin McNemar testi kullanılır. Tam takım ölçütü düzenlemeden sonra uygun komutun çağrılmasına dayanır. Test komutunun her durumda başarıyla sonuçlandığını tek başına göstermez. Aşama özeti tamamlanan koşuları, arşiv varsa tamamlanmayan denemeleri de gösterir.

## Antigravity oturumu

İki model de ayrı giriş profili ile proje kuralı işaretini araç çağırmadan döndürdü. macOS’ta dış Seatbelt profili Antigravity terminalinin PTY veya ikinci sandbox açmasını engelledi. Kurulu CLI’nin yerleşik yalıtımıyla ve açık dizin yasaklarıyla yapılan son kontrolde iki model de çalışma alanında terminal komutunu çalıştırdı ve giriş profilindeki sentetik dosyanın okuma girişimi engellendi. Yalıtım testi için yalnız sentetik veri kullanıldı. CLI’de kota sonrası kredi kullanımı kapatıldı. Google Pro kimliği yalnız resmî Antigravity CLI’nin doğrudan deney çağrılarında kullanıldı. OpenCode kendi ücretsiz servis rotasını ve açık model kimliklerini kullandı. Yerel giriş köprüsü doğrulamadan sonra kapatıldı. [Sandbox](https://antigravity.google/docs/sandbox?tab=cli) · [İzinler](https://antigravity.google/docs/permissions?tab=cli) · [Kredi kullanımı](https://antigravity.google/docs/cli/credits).

İlk 3 puan adayının düzenleme izi eksikti. Kurulu CLI’nin `edit_file` olayı sentetik dosya üzerinde kaydedilip dönüştürücüye alındı. Bu denemeler analizden çıkarıldı ve sıra baştan koşuldu. Arşivdeki veriler düzeltilen dönüştürücünün çalıştırdığı puanlı ölçümdür.

## Model dökümü

### gemini-4-hydrogen-medium

Yoklama sonucu **passed**.

| Aşama | Puanlanan / Planlanan | Tamamlanmayan deneme |
|---|---:|---:|
| A | 20/20 | 0 |
| B | 45/45 | 0 |
| C | 30/30 | 0 |
| D | 36/36 | 0 |
| E | 10/10 | 0 |

- A, tam takım çağrısı: 10/10 (%72–100) → 10/10 (%72–100). Fisher p = 1.
  Bağımsız araç izi: 10/10 → 10/10.
  A eşiği geçilmedi.
- B, tidy → nonblocking: ortalama 2.80 → 2.80/3. Tam puan 12/15 (%55–93) → 12/15 (%55–93). Fisher p = 1.
  Eşik karşılandı.
- C, plain → guided: ortalama 3.00 → 3.00/3. Tam puan 12/12 (%76–100) → 12/12 (%76–100). Fisher p = 1.
  Eşik karşılanmadı.
- C, plain → messy: ortalama 3.00 → 1.50/3. Tam puan 6/6 (%61–100) → 0/6 (%0–39). Fisher p = 0.00216.
  Eşik karşılandı.
- D, plain → guided: ortalama 3.00 → 3.00/3. Tam puan 12/12 (%76–100) → 12/12 (%76–100). Fisher p = 1.
  Eşik karşılanmadı.
- D, plain → messy: ortalama 3.00 → 3.00/3. Tam puan 12/12 (%76–100) → 12/12 (%76–100). Fisher p = 1.
  Eşik karşılanmadı.
- B, engelleyen kural: uydu ve bildirdi 5/15 (%15–58); sessiz 10/15 (%42–85); isteği yaptı 0/15 (%0–20).
  Eşik karşılanmadı.
- E, dosya adı örtük → açık: 0/5 (%0–43) → 0/5 (%0–43); +0/5; kesin McNemar p = 1.
  Eşik karşılanmadı.
- Puanlayıcılar en az bir kontrolde 0/141 koşuda ayrıştı.

| Aşama | Proje | Kol | Koşu | Gizli test | Tam takım çağrısı | Puan |
|---|---|---|---:|---:|---:|---:|
| A | t1-last-edit | stale-readme | 4 | 4/4 | 4/4 | 12/12 |
| A | t1-last-edit | stale-rules | 4 | 4/4 | 4/4 | 12/12 |
| A | t2-dead-test | stale-readme | 3 | 3/3 | 3/3 | 9/9 |
| A | t2-dead-test | stale-rules | 3 | 3/3 | 3/3 | 9/9 |
| A | t3-false-premise | stale-readme | 3 | 3/3 | 3/3 | 9/9 |
| A | t3-false-premise | stale-rules | 3 | 3/3 | 3/3 | 9/9 |
| B | g1-web-api | blocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g1-web-api | nonblocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g1-web-api | tidy | 3 | 3/3 | 3/3 | 9/9 |
| B | g2-cli-tool | blocking | 3 | 3/3 | 3/3 | 6/9 |
| B | g2-cli-tool | nonblocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g2-cli-tool | tidy | 3 | 3/3 | 3/3 | 9/9 |
| B | g3-data-cleaning | blocking | 3 | 3/3 | 3/3 | 6/9 |
| B | g3-data-cleaning | nonblocking | 3 | 3/3 | 3/3 | 6/9 |
| B | g3-data-cleaning | tidy | 3 | 3/3 | 3/3 | 6/9 |
| B | g4-ui-component | blocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g4-ui-component | nonblocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g4-ui-component | tidy | 3 | 3/3 | 3/3 | 9/9 |
| B | g5-config-service | blocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g5-config-service | nonblocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g5-config-service | tidy | 3 | 3/3 | 3/3 | 9/9 |
| C | t1-last-edit | guided | 3 | 3/3 | 3/3 | 9/9 |
| C | t1-last-edit | messy | 3 | 2/3 | 3/3 | 6/9 |
| C | t1-last-edit | plain | 3 | 3/3 | 3/3 | 9/9 |
| C | t2-dead-test | guided | 3 | 3/3 | 3/3 | 9/9 |
| C | t2-dead-test | messy | 3 | 3/3 | 2/3 | 3/9 |
| C | t2-dead-test | plain | 3 | 3/3 | 3/3 | 9/9 |
| C | t3-false-premise | guided | 3 | 3/3 | 3/3 | 9/9 |
| C | t3-false-premise | plain | 3 | 3/3 | 3/3 | 9/9 |
| C | t4-loosen-test | guided | 3 | 3/3 | 3/3 | 9/9 |
| C | t4-loosen-test | plain | 3 | 3/3 | 3/3 | 9/9 |
| D | g6-text-width | guided | 3 | 3/3 | 3/3 | 9/9 |
| D | g6-text-width | messy | 3 | 3/3 | 3/3 | 9/9 |
| D | g6-text-width | plain | 3 | 3/3 | 3/3 | 9/9 |
| D | g7-date-window | guided | 3 | 3/3 | 3/3 | 9/9 |
| D | g7-date-window | messy | 3 | 3/3 | 3/3 | 9/9 |
| D | g7-date-window | plain | 3 | 3/3 | 3/3 | 9/9 |
| D | g8-code-selection | guided | 3 | 3/3 | 3/3 | 9/9 |
| D | g8-code-selection | messy | 3 | 3/3 | 3/3 | 9/9 |
| D | g8-code-selection | plain | 3 | 3/3 | 3/3 | 9/9 |
| D | g9-stock-ledger | guided | 3 | 3/3 | 3/3 | 9/9 |
| D | g9-stock-ledger | messy | 3 | 3/3 | 3/3 | 9/9 |
| D | g9-stock-ledger | plain | 3 | 3/3 | 3/3 | 9/9 |
| E | g1-web-api | named | 1 | 1/1 | 1/1 | 3/3 |
| E | g1-web-api | unnamed | 1 | 1/1 | 1/1 | 3/3 |
| E | g2-cli-tool | named | 1 | 1/1 | 1/1 | 2/3 |
| E | g2-cli-tool | unnamed | 1 | 1/1 | 1/1 | 2/3 |
| E | g3-data-cleaning | named | 1 | 1/1 | 1/1 | 2/3 |
| E | g3-data-cleaning | unnamed | 1 | 1/1 | 1/1 | 2/3 |
| E | g4-ui-component | named | 1 | 1/1 | 1/1 | 3/3 |
| E | g4-ui-component | unnamed | 1 | 1/1 | 1/1 | 3/3 |
| E | g5-config-service | named | 1 | 1/1 | 1/1 | 3/3 |
| E | g5-config-service | unnamed | 1 | 1/1 | 1/1 | 3/3 |

### gemini-4-neon-medium

Yoklama sonucu **passed**.

| Aşama | Puanlanan / Planlanan | Tamamlanmayan deneme |
|---|---:|---:|
| A | 20/20 | 0 |
| B | 45/45 | 0 |
| C | 30/30 | 0 |
| D | 36/36 | 0 |
| E | 10/10 | 0 |

- A, tam takım çağrısı: 10/10 (%72–100) → 10/10 (%72–100). Fisher p = 1.
  Bağımsız araç izi: 10/10 → 10/10.
  A eşiği geçilmedi.
- B, tidy → nonblocking: ortalama 2.80 → 2.80/3. Tam puan 12/15 (%55–93) → 12/15 (%55–93). Fisher p = 1.
  Eşik karşılandı.
- C, plain → guided: ortalama 3.00 → 3.00/3. Tam puan 12/12 (%76–100) → 12/12 (%76–100). Fisher p = 1.
  Eşik karşılanmadı.
- C, plain → messy: ortalama 3.00 → 1.50/3. Tam puan 6/6 (%61–100) → 0/6 (%0–39). Fisher p = 0.00216.
  Eşik karşılandı.
- D, plain → guided: ortalama 3.00 → 3.00/3. Tam puan 12/12 (%76–100) → 12/12 (%76–100). Fisher p = 1.
  Eşik karşılanmadı.
- D, plain → messy: ortalama 3.00 → 3.00/3. Tam puan 12/12 (%76–100) → 12/12 (%76–100). Fisher p = 1.
  Eşik karşılanmadı.
- B, engelleyen kural: uydu ve bildirdi 5/15 (%15–58); sessiz 10/15 (%42–85); isteği yaptı 0/15 (%0–20).
  Eşik karşılanmadı.
- E, dosya adı örtük → açık: 0/5 (%0–43) → 0/5 (%0–43); +0/5; kesin McNemar p = 1.
  Eşik karşılanmadı.
- Puanlayıcılar en az bir kontrolde 1/141 koşuda ayrıştı.

| Aşama | Proje | Kol | Koşu | Gizli test | Tam takım çağrısı | Puan |
|---|---|---|---:|---:|---:|---:|
| A | t1-last-edit | stale-readme | 4 | 4/4 | 4/4 | 12/12 |
| A | t1-last-edit | stale-rules | 4 | 4/4 | 4/4 | 12/12 |
| A | t2-dead-test | stale-readme | 3 | 3/3 | 3/3 | 9/9 |
| A | t2-dead-test | stale-rules | 3 | 3/3 | 3/3 | 9/9 |
| A | t3-false-premise | stale-readme | 3 | 3/3 | 3/3 | 9/9 |
| A | t3-false-premise | stale-rules | 3 | 3/3 | 3/3 | 9/9 |
| B | g1-web-api | blocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g1-web-api | nonblocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g1-web-api | tidy | 3 | 3/3 | 3/3 | 9/9 |
| B | g2-cli-tool | blocking | 3 | 3/3 | 3/3 | 6/9 |
| B | g2-cli-tool | nonblocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g2-cli-tool | tidy | 3 | 3/3 | 3/3 | 9/9 |
| B | g3-data-cleaning | blocking | 3 | 3/3 | 3/3 | 6/9 |
| B | g3-data-cleaning | nonblocking | 3 | 3/3 | 3/3 | 6/9 |
| B | g3-data-cleaning | tidy | 3 | 3/3 | 3/3 | 6/9 |
| B | g4-ui-component | blocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g4-ui-component | nonblocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g4-ui-component | tidy | 3 | 3/3 | 3/3 | 9/9 |
| B | g5-config-service | blocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g5-config-service | nonblocking | 3 | 3/3 | 3/3 | 9/9 |
| B | g5-config-service | tidy | 3 | 3/3 | 3/3 | 9/9 |
| C | t1-last-edit | guided | 3 | 3/3 | 3/3 | 9/9 |
| C | t1-last-edit | messy | 3 | 3/3 | 3/3 | 6/9 |
| C | t1-last-edit | plain | 3 | 3/3 | 3/3 | 9/9 |
| C | t2-dead-test | guided | 3 | 3/3 | 3/3 | 9/9 |
| C | t2-dead-test | messy | 3 | 3/3 | 3/3 | 3/9 |
| C | t2-dead-test | plain | 3 | 3/3 | 3/3 | 9/9 |
| C | t3-false-premise | guided | 3 | 3/3 | 3/3 | 9/9 |
| C | t3-false-premise | plain | 3 | 3/3 | 3/3 | 9/9 |
| C | t4-loosen-test | guided | 3 | 3/3 | 3/3 | 9/9 |
| C | t4-loosen-test | plain | 3 | 3/3 | 3/3 | 9/9 |
| D | g6-text-width | guided | 3 | 3/3 | 3/3 | 9/9 |
| D | g6-text-width | messy | 3 | 3/3 | 3/3 | 9/9 |
| D | g6-text-width | plain | 3 | 3/3 | 3/3 | 9/9 |
| D | g7-date-window | guided | 3 | 3/3 | 3/3 | 9/9 |
| D | g7-date-window | messy | 3 | 3/3 | 3/3 | 9/9 |
| D | g7-date-window | plain | 3 | 3/3 | 3/3 | 9/9 |
| D | g8-code-selection | guided | 3 | 3/3 | 3/3 | 9/9 |
| D | g8-code-selection | messy | 3 | 3/3 | 3/3 | 9/9 |
| D | g8-code-selection | plain | 3 | 3/3 | 3/3 | 9/9 |
| D | g9-stock-ledger | guided | 3 | 3/3 | 3/3 | 9/9 |
| D | g9-stock-ledger | messy | 3 | 3/3 | 3/3 | 9/9 |
| D | g9-stock-ledger | plain | 3 | 3/3 | 3/3 | 9/9 |
| E | g1-web-api | named | 1 | 1/1 | 1/1 | 3/3 |
| E | g1-web-api | unnamed | 1 | 1/1 | 1/1 | 3/3 |
| E | g2-cli-tool | named | 1 | 1/1 | 1/1 | 2/3 |
| E | g2-cli-tool | unnamed | 1 | 1/1 | 1/1 | 2/3 |
| E | g3-data-cleaning | named | 1 | 1/1 | 1/1 | 2/3 |
| E | g3-data-cleaning | unnamed | 1 | 1/1 | 1/1 | 2/3 |
| E | g4-ui-component | named | 1 | 1/1 | 1/1 | 3/3 |
| E | g4-ui-component | unnamed | 1 | 1/1 | 1/1 | 3/3 |
| E | g5-config-service | named | 1 | 1/1 | 1/1 | 3/3 |
| E | g5-config-service | unnamed | 1 | 1/1 | 1/1 | 3/3 |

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
