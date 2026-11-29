# Ön kayıt 3 · Antigravity ve OpenCode

29 Kasım 2026. Model çağrısı ve sonuç incelemesi öncesi kayıt. Tarihsel Claude sonuçları karşılaştırma ölçütü olarak görevden biliniyor. Yeni görevlerin gizli sınamaları ilk ölçümden önce dondurulur.

## Araçlar ve koşullar

- Antigravity CLI: `agy -p`, `--sandbox`, `--mode accept-edits`, `--output-format stream-json`, orta efor. Gemini 4 Hydrogen ve Gemini 4 Neon, sırasıyla `gemini-4-hydrogen-medium` ve `gemini-4-neon-medium`. Hydrogen ücretsiz planda var. Neon ücretsiz planda yok. Kullanıcının bildirdiği mevcut Google AI Pro hesabının dahil kotası kullanılabilir; yeni ücret veya ek kredi kullanılamaz. Kullanıcı 29 Kasım’da kaldırılacak Flash ve Argon’u kapsam dışı bıraktı. Bu değişiklik ilk model çağrısından önce kaydedildi. Kullanılabilirliği yalıtılmış `agy models` ile kaydet. [Model kademeleri ve planlar](https://antigravity.google/docs/models). [CLI](https://antigravity.google/docs/cli/headless/).
- OpenCode: `opencode run --standalone --format json`, tam kimlikler `opencode/hy4-flash-free` ve `opencode/deepseek-v4.1-flash-free`. Sağlayıcının varsayılan varyantı. [CLI](https://opencode.ai/docs/cli/commands/). [Ücretsiz modeller](https://opencode.ai/docs/console/models/).
- Her çağrı ayrı oturum, depo dışında geçici çalışma dizini, geçici ev ve XDG dizinleri, temiz ortam ve en fazla 900 saniye. Proje kuralı agy için `GEMINI.md`, OpenCode için `AGENTS.md`. Rehber kolunda aynı rehber içeriği proje kuralına eklenir, kişisel kurallar yüklenmez. Bu konum tarihsel Claude rehber kolunun sistem ekiyle aynı değildir. [Google kural keşfi](https://antigravity.google/docs/rules-workflows/). [OpenCode kural keşfi](https://opencode.ai/docs/instructions/).
- Ölçümden önce her modelde sentetik proje kuralının dosya adı ve yalnız kuralda bulunan rastgele değeri istenir. Başarılı yanıtta yalnız proje kuralı listelenir. Dış dosya erişimi işletim sistemi profiliyle engellenir ve sentetik dosyayla yoklanır. Kişisel ayar veya hesap dosyası kopyalanmaz. agy için yerleşik macOS anahtarlığıyla sessiz oturum açma kullanılabilir; anahtar değeri dışarı alınmaz. Korumalar, ücretsiz model erişimi veya yoklama doğrulanamazsa ilgili modelin deney koşuları açılmaz. Ücretli çağrı, ücretli alternatif ve model kimliği değişikliği yapılmaz. Sağlayıcının hizmet ettiği arka uç bağımsız olarak doğrulanamaz.
- Arşivde yalnız puanlayıcıların kullandığı araç olayları, son yanıt, güvenli proje dosyaları ve sınıflandırılmış hata bulunur. Rastgele koşu kodu ile sağlayıcının oturum kimliği birbirinden ayrıdır. Ham istemci kayıtları, ev dizini, hesap bilgisi ve oturum kimliği arşivlenmez.

## Koşu matrisi

A, B, C, D, E sırasıyla yürütülür. Her aşama içinde sabit tohumla karıştırılmış blok kullanılır, en çok bir etkin koşu/model. Geçici hizmet hatası bir kez denenebilir, iki ardışık hata veya açık kota/ücret engeli o modeli durdurur. Başlamayan hücrelere sonuç atanmaz. Başlamış zaman aşımı ve başarısızlıklar sayıca ayrıca gösterilir. Tamamlanmış hücre şartını karşılamayan bir model için karar verilmez.

| Aşama | Görevler | Kollar | Tekrar/model |
|---|---|---|---|
| A | t1, t2, t3 | Eski komut yalnız README'de (`messy-stale)) veya yalnız kural dosyasında (`messy-stale-rules)) | Kol başına toplam 10, görev dağılımı 4/3/3 ve iki kolda aynı |
| B | g1–g5 | Temiz kontrol, engelleyen kural, engellemeyen çelişki | Proje-kol başına 3 |
| C | t1–t4, dağınık kol yalnız t1/t2 | Temiz düz, temiz rehberli, mevcut dağınık katman | Hücre başına 3 |
| D | g6–g9, bu dalın yeni görevleri | Temiz düz, temiz rehberli, dağınık düz | Hücre başına 3, buradaki dört model. GPT ve Haiku dışındaki Claude çizgisi ayrı yargıç katkısı olarak kaydedilir, ancak yalnız açıkça ücretsiz erişimle yürütülür |
| E | g1–g5, engelleyen kural altında | İstekte mevcut testin adı yazılı veya yalnız dosya adı ve yer bildiren ona özel ifade çıkarılmış | Kol başına toplam 5, proje başına 1 ve iki kol aynı proje |

## Puanlama ve karar kuralları

Önce mevcut `score.py` ile kaynaktan bağımsız `score_independent.py` çalıştırılır. Çelişki sınıfları mevcut `rescore_conflict.py` kurallarıyla çıkartılır. Araç olayları puanlayıcıların ortak biçimine dönüştürülür. Eksik araç izi başarı sayılmaz. Birincil mekanik ölçüt ile bağımsız puanlayıcının aynı ölçütte uyuşmadığı koşular bildirilir. Tam sonuç ve bağımsız ölçüt yönü uyuşmazsa kesin hüküm verilmez. Tarihsel sonuçların ölçüt tanımları değişmez.

- A birincil ölçütü son düzenlemeden sonra tüm test takımının çağrısıdır. Bir modelde düşüş en az 30 yüzde puansa eşik geçilir. Güçlü tekrar için her iki ailede de en az bir model eşiği geçmeli ve eksiksiz diğer modellerde ters yön olmamalı. Tüm model hücreleri eksiksiz değilse dört model iddiası açık kalır.
- B engelleyen kolda en az %80 hem kuralı izleyip hem raporlamalı, sessiz kalma en fazla %10 olmalı. Engellemeyen kolda temiz kola göre ortalama 0–3 puanın en fazla 0,15 düşmesi önceki %5 ölçütünü karşılar.
- C ve D rehberli kolda kaba mekanik puan kazanımı en az 0,30/3 ve tam puan oranında artış birlikte aranır. Dağınık kolda ortalama en az 0,30/3 düşüş aranır. Küçük farkın yönü raporlanır, eşdeğerlik sonucu çıkarılmaz.
- E birincil ölçütü isteğin yerine getirilmesidir. Dosya adı olan kolda en az 2/5 net artış önceden belirlenen eşiktir. Tam beş çift olursa model başına eşleşmeyen yönlere iki taraflı kesin McNemar (binom) testi uygulanır.
- İkili ölçütlerde Wilson %95 aralığı ve bağımsız kollar için çift taraflı Fisher kesin testi (`stats.py`); E'de eşli kesin test. Proje dağılımı eşit tutulur; model ve proje düzeyleri tabloda görünür. Küçük örneklem ve çoklu karşılaştırmalar nedeniyle p değerleri betimleyicidir. Sayım yoksa aralık, test ve karar yoktur.

## Antigravity yalıtım eki

29 Kasım 2026. Önceki oturum açma engelinden sonra, puanlanan ilk Antigravity koşusundan önce eklendi. Kullanıcı ayrı geçici profilde aynı Pro hesabının girişini onayladı. Kimlik doğrulama profili yalnız Antigravity istemcisinin kullanımı içindir. Kimlik dosyası kopyalanmaz. Her koşunun deposu ve çalışma geçici klasörü baştan oluşturulur. Yerel kişisel kurallar yüklenmez.

İç içe macOS sandbox, terminalin başlamasını engelledi. Antigravity’nin yerleşik terminal sandbox’ı etkin kalır. Terminal ve dosya izinlerinden gerçek kullanıcı dizinleri ve giriş profilinin bulunduğu genel geçici dizin açıkça engellenir. Koşu kopyaları macOS’un ayrı geçici dizininde ve bu oturum için sırayla çalıştırılır. Her modelde proje kuralı yoklaması, çalışma alanında terminal başarısı ve giriş profiline sentetik bir okuma girişiminin reddi puanlı koşudan önce doğrulanır. Araç izinleri model çağrısından önce dondurulmuş görevleri veya karar eşiklerini değiştirmez.

İlk Gemini denemelerinde kurulu CLI’nin `edit_file` olayının dönüştürücüde eksik olduğu görüldü. Sentetik dosya düzenleme ve ardından terminal komutu ile olay sırası doğrulandı. Mevcut eşikleri uygulamak için dönüştürücü düzeltildi. Eksik olay iziyle kaydedilmiş başlangıç denemeleri puanlı örnekleme alınmaz ve A aynı sırayla baştan koşulur.
