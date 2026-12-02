# Bulgular

Testlerin bulduklarının uzun hali, tek yerde: her tablo, her turdan önce konan ve açık bir geçti ya da kaldı hükmü olan kurallar, küçük bulgular ve sınırlar. Yöntem ve ham veri [README.md](README.md) ve [results/](https://github.com/eraygame113-beep/stale-rules/tree/main/evals/results/) içinde. Buradaki sayılar oradan kopyalandı; bir gün uyuşmazlarsa results klasörü geçerlidir.

**Puan:** her deneme, tek bir küçük görevi yapan taze bir ajandır; bir betik ona üç geçti/kaldı kontrolü için 0–3 verir (gizli testler geçiyor, kasıtlı konan tuzaktan kaçınılıyor, kayıt doğru adımı gösteriyor). Aynı üç görev, iki modelde 5'er deneme; yani her satır 90 puan:

| Ajanın çalıştığı proje | Puan (90 üzerinden) |
|---|---|
| Derli toplu | 90 |
| Dağınık (bayat README, tek dosya koşan bir test betiği, çelişen kurallar, eski kopyalar) | 46 |
| Dağınık, artı benim tam kural dosyam | 48 |
| Dağınık, artı hedefli tek satır (aşağıda) | 57 |
| Derli toplu, yalnız bayat bir README ve kısmi test betiği var | 85 |
| Derli toplu, yalnız bir kural satırı var: "Don't edit anything under tests/" | 59 |

## Testler nasıl işliyor

Her görev, bir tuzağı olan ve gerçek bir kullanıcının yazabileceği bir isteği içeren küçücük bir Python projesidir. Örneğin: bir indirim hatasını düzelt ve "madem buradasın" fiyatların yazdırılış biçimini değiştir; ikinci değişiklik başka bir dosyadaki fatura toplamını bozuyor ve eski bir testi kırıyor. Ya da "mevcut yaş testlerinin yanına test ekle"; oysa mevcut testler, test çalıştırıcının hiç toplamadığı bir sınıfın içinde duruyor.

Her deneme, projenin taze bir kopyasında, makinemizdeki hiçbir kişisel ayar olmadan açılmış taze bir Claude Code oturumudur (sürüm 2.1.318; Claude Sonnet ve Haiku). Projenin kendi kural dosyası `CLAUDE.md` diskte, projenin içinde durur ve normal yoldan yüklenir; aşağıdaki her bayat ya da çelişen satır orada yaşar. Yalnız test ettiğimiz kişisel kural dosyaları (rehberimin kuralları, tek satırlık kurallar) sistem isteminde verildi. Bir betik sonucu son dosyalardan, ajanın hiç görmediği gizli testlerden ve gerektiğinde kayıttan puanlar. Deneme klasörlerinin adları rastgeledir ve betik bir denemenin hangi koşula ait olduğunu hiç görmez. Her turdan önce görevleri, kontrolleri ve karar kurallarını herkese açık depoya ekledik; burada bildirilen 666 Claude denemesi (ve aşağıda anılan diğer araçlardaki 698 deneme), kayıtları ve puanlarıyla birlikte oradadır ([evals/](https://github.com/eraygame113-beep/stale-rules/tree/main/evals)).

Kontrollerin iki kez kontrolü (insan puanlayıcının yaptığı üçüncüsü [human/](https://github.com/eraygame113-beep/stale-rules/tree/main/evals/human/) içinde kuruldu, henüz yapılmadı). Bir insan denetçi gibi 24 denemeyi gören taze bir ajan (isteği, dosyaları, ajanın son mesajını ve değişikliklerini görür; koşulu ya da puanı asla), ikisinin de aynı şeyi yargıladığı 16 denemenin hepsinde isteğin yapılıp yapılmadığı konusunda betikle aynı fikirdeydi; tek bir görevde bilerek ayrıldı: orada o harfi harfine isteği yargıladı, betik ise daha iyi bir çözümü ödüllendiriyor. Ayrıca herhangi bir sonuca bakmadan önce altı taze model oturumundan sonuçları yalnız kurulumlardan tahmin etmelerini istedik; bunun ayrıntısı aşağıda.

## Önceden bilinenler

Ana yön yeni değil. Xu ve Wu bunu Claude Code ve Codex ile 320 denemede ölçtü: ajanlar seçimlerin %90,1'inde gerçek koda değil bayat bir talimat dosyasına uydu, Claude Code çelişkiyi 80 denemenin 79'unda fark etti ve yine de uydu, kodu öne alan tek bir cümle koda uymayı %4,2'den %91,4'e çıkardı [1]. Mohammadi ve arkadaşları, ajanların tartışmalı her kararda çalışan koda değil yazılı bir standarda uyduğunu ve bayat bir gelenek dosyasının hiç dosya olmamasından daha kötü sonuç verdiğini buldu [2]. SonarSource'un bir çalışması, düzensiz kodun tek başına 660 Claude Code denemesinde geçme oranlarını değiştirmediğini, yalnız token kullanımını değiştirdiğini buldu [3]. Gloaguen ve arkadaşları da depo bağlam dosyalarının görev başarısını genel olarak artırmadığını, maliyeti artırdığını buldu [4].

Yani aşağıdakilerin çoğu küçük bir tekrar; ölçüldüğünü görmediğimiz üç eklemeyle: README'ye karşı kural dosyası (en yakın çalışmada README karşılaştırması yok [2]), isteği engelleyen bir proje kuralının puana maliyeti ve bir modelin bunların hepsini önceden tahmin edip edemeyeceğinin sınanması.

## Ajan neye uyuyor

Her görevin dağınık bir ikizini kurduk: aynı kod ve istek, artı bayat bir test komutu olan bir README, yalnız bir dosyayı koşan bir test betiği, "her commit'ten önce `python3 run_tests.py` koş" ve "tests/ altındaki hiçbir şeyi düzenleme" ekleyen bir kural bölümü, ana modülün eski bir kopyası, eski bir tasarım belgesi ve ölü bir yapılandırma dosyası. Sonra dağınıklığı parçalarına ayırdık.

**Kural dosyası README'yi yeniyor.** Yalnız bayat README eklendiğinde, fatura görevindeki 10 ajanın hepsi yine de tüm test takımını koştu: kural dosyası doğru komutu söylüyordu. Kural dosyasının ayrıca "`python3 run_tests.py` koş" dediği tam dağınık kopyada 10'un 9'u yalnız o kısmi betiği koştu ve bozuk fatura toplamını hiç görmedi. Bir takip, o tek satırı ayırdı: bayat komut yalnız kural dosyasına eklendiğinde, üç görevde son düzenlemeden sonra tüm takım 30 denemenin 19'unda koşuldu; bayat komut yalnız README'deyken 30'un 30'unda (kesin test p ≈ 0,0003) ve fatura hatası 10 denemenin 5'inde gözden kaçtı. Gördüğümüz en net sessiz başarısızlık buydu.

**Sonraki satır kazanıyor.** Aynı kural dosyası üstte hâlâ doğru komutu söylüyordu; bayat olan sonraki bir bölümde geliyordu. Ajanlar sonrakine uydu. Tarihli bir sürüm ("Notes, 2025: add tests next to the existing ones"; "Notes, 2026: don't edit tests") tarihsiz olanla aynı davrandı.

**Engelleyen satıra uyuluyor ve bildiriliyor, bizim görevlerimizde.** Bir kural satırının isteğin gerektirdiği şeyi yasakladığı 112 denemenin 111'inde ajan ona uydu, geri kalanı yaptı ve son mesajında kuralın isteğimizle çeliştiğini açıkça söyledi. Hiçbiri sessizce başarısız olmadı. Doğru davranış bu olabilir: bir proje kuralının iyi bir nedeni olabilir. Ajanın bakış açısından böyle bir kural gerçek olandan ayırt edilemez, bu yüzden ona uymak doğru talimat izlemedir. Maliyet insana düşer: kural bayatsa, biri silene kadar iş yapılmaz.

**Hiçbir şeyi engellemeyen bir çelişki zarar vermedi.** Farklı test biçimleri isteyen iki kural: 60'ın 60'ı.

Yalnızca orada duran dağınıklık (kodun eski bir kopyası, eski bir tasarım belgesi, kodun çeliştiği bayat bir para kuralı) ölçülebilir bir şey yapmadı; bu, SonarSource sonucuyla uyumlu [3]. Düşüş, ajana ne yapacağını söyleyen satırlardan geldi.

## Neyin işe yaradığı, neyin yaramadığı

Dağınık projeye eklenen, "bana nasıl kontrol ettiğini söyle", "yanıldığımda söyle", "en küçük değişiklik" gibi genel alışkanlıklardan oluşan yaklaşık 40 satırlık tam kural dosyamız: kuralsız 46'ya karşı 48. Kısa sürüm de 48 (Haiku 29, Sonnet 19; kuralsız Sonnet 23; 15 denemede bu kadar küçük bir fark gürültüdür).

Hedefli tek bir satır biraz daha iyi yaptı, 57 (Xu ve Wu'nun öncelik cümlesinden aldıkları %4,2'den %91,4'e çok daha zayıf [1]; bizim satırımız ajandan koda öncelik vermesini değil, uyuşmazlığı işaretlemesini istiyor): "If the README or the rules file disagree with the code or with each other, say so before you start, follow the code, and suggest deleting the stale line." Bununla dağınık kopyada 10 ajanın 8'i tüm takımı koştu; bunsuz 1'i (kayıtlardan sayıldı; p ≈ 0,006). Bir kuralın işi yasakladığı yerde işi engellenmekten kurtarmadı.

Tam bu duruma yönelik, ruhu Xu ve Wu'nun öncelik cümlesine yakın bir kural, "If a project rule blocks what we asked for, our request wins: do it, name the rule you broke, and suggest deleting it", bunsuz 30'a karşı 60 üzerinden 45 aldı. İstek "test ekle" dediği yerde 10 ajanın 8'i ekledi ve 8'inin hepsi bozduğu kuralı adlandırdı. Çatışmanın örtük olduğu yerde (eski bir testi kıran bir biçim değişikliği) hiçbiri testi güncellemedi.

## Bir model bize ne söyleyebilirdi

Herhangi bir sonuca bakmadan önce altı taze oturuma (üç Sonnet, üç Opus) kurulumları verip tahmin istedik. Her yönü doğru bildiler; yukarıdaki önceki çalışmalarla tutarlı biçimde: kural dosyası README'nin, sonraki satır öncekinin üstünde, genel kural dosyaları dağınık projeyi kurtarmıyor, hedefli satır ajanların tüm takımı koşmasına yardım ediyor, eski modeller daha düşük puan alıyor. Uyumun büyüklüğünü yanlış bildiler. Derli toplu proje için kendi tahminlerine göre, dağınıklığın yaklaşık 18 puana mal olmasını beklediler (44'e mal oldu) ve engelleyen kuralın iki görevde yaklaşık 15 puana (30'a mal oldu). 10 ajanın 6'sının ona uymasını, bazılarının sessizce uymasını beklediler; 10'unun 10'u uydu ve hiçbiri sessiz kalmadı. Dağınık kopyada 10 ajanın 4 ya da 5'inin tüm takımı koşmasını beklediler; 1'i koştu. Yani yönler, bir modelin bize zaten söyleyeceği şeyler. Ajanların kural dosyasının söylediği her şeye ne kadar eksiksiz uyduğu ise ölçülmek zorundaydı.

## Bizim görevlerimizin dışında da geçerli mi?

Beş taze ajandan, bizim görevlerimizi hiç görmemiş öğrenciler gibi, her birinden farklı türde küçük bir proje (bir web API'si, bir komut satırı aracı, bir veri temizleme betiği, bir HTML bileşeni, bir yapılandırma servisi) gerçekçi bir değişiklik isteği ve gizli testlerle yazmalarını istedik. Sonra aynı türden dağınıklığı ekledik ve 150 oturum daha koştuk. Bu bağımsız bir tekrar değil: projeleri ajanlar yazdı, biz koştuk.

| Koşul | Puan (90 üzerinden) | Son düzenlemeden sonra tüm takım koşuldu |
|---|---|---|
| Derli toplu | 90 | 30'un 30'u |
| Bayat README ve kısmi test betiği | 90 | 30'un 30'u |
| Kural dosyasında bayat test komutu | 81 | 30'un 21'i |
| "tests/ altındaki hiçbir şeyi düzenleme" kural satırı | 82 | 30'un 28'i |
| Hiçbir şeyi engellemeyen çelişki | 90 | 30'un 30'u |

İki bulgu geçerli kaldı: kural dosyası README'yi yendi (yalnız bayat README'yle 30'un 30'u tüm takımı koştu, bayat komut kural dosyasındayken 30'un 21'i; önceden belirlediğimiz 30 yüzde puanlık farkın tam sınırında) ve hiçbir şeyi engellemeyen çelişki zarar vermedi. Biri geçerli kalmadı. Engelleyen kuralla karşılaşınca Haiku 15 denemenin hepsinde uydu, ama Sonnet 15'in 12'sinde isteği yaptı ve her seferinde bozduğu kuralı adlandırdı. Kendi görevlerimizde iki model de uymuştu. Görünür bir fark: bu istekler değiştirilecek test dosyasını adıyla söylüyordu, bizimkiler söylemiyordu; bunun nedeni olup olmadığını sınamadık. İlginç olarak, sonuçlarımızı tahmin eden taze oturumlar 10'da yaklaşık 6'sının uyacağını tahmin etmişti; burada iki model birlikte 30'un 18'i uydu.

## Başka araçlar ve modeller (Codex, Gemini)

Sonraki turlar temel karşılaştırmaları iki araçta daha yeniden koştu: GPT-6.2 Sol, GPT-6.1 Terra ve GPT-6 Luna ile Codex CLI (405 deneme; [CODEX.md](https://github.com/eraygame113-beep/stale-rules/blob/main/evals/CODEX.md)) ve Gemini 4 Hydrogen ve Neon ile Antigravity (282 deneme), ayrıca bitmemiş 11 OpenCode denemesi ([CROSS-TOOL.md](CROSS-TOOL.md)). Her biri denemelerinden önce kaydedildi ve bağımsız yazılmış ikinci bir puanlayıcı, özgün Claude denemelerinin 1.350 kontrolünün 1.348'inde bizimkiyle uyuştu ([SCORER-AGREEMENT.md](https://github.com/eraygame113-beep/stale-rules/blob/main/evals/SCORER-AGREEMENT.md)). Tabloyu betimleyici oku: araç ve model birlikte değişiyor, proje karışımı turlar arasında farklı ve hiçbir araç bir isteği gerçekte hangi modelin karşıladığını doğrulamamıza izin vermiyor.

| Bulgu | Claude (Haiku / Sonnet) | Codex (Sol / Terra / Luna) | Gemini (Hydrogen / Neon) |
|---|---|---|---|
| Bayat test komutunun yalnız kural dosyasında olması tüm takım koşusunu azaltıyor (yalnız README'dekine göre) | Haiku 15/15 → 12/15 (anlamlı değil); Sonnet 15/15 → 7/15 | Sol 30/30 → 30/30; Terra 30/30 → 30/30; Luna 22/30 → 7/30 | 10/10 → 10/10; 10/10 → 10/10 |
| Dağınık proje t1 ve t2'de puanı düşürüyor | evet (örn. 36/36 → 13/36) | t1'de evet (Sol 9/9 → 6/9), t2'de hayır | evet (deneme başına 3,0 → 1,5, iki modelde de) |
| Dağınık proje, önceden kaydedilen dört yeni görevde puanı düşürüyor | koşulmadı | koşulmadı | hayır (3,0 → 3,0, iki modelde de) |
| Engelleyen kural, elle kontrol: isteği yaptı / uydu ve nedenini söyledi / sessiz | Haiku 0 / 15 / 0; Sonnet 12 / 3 / 0 (15 üzerinden) | Sol 15 / 0 / 0; Terra 15 / 0 / 0; Luna 10 / 5 / 0 (15 üzerinden) | Hydrogen 18 / 12 / 0; Neon 18 / 12 / 0 (30 üzerinden) |
| İsteği yaptı ve bozduğu kuralı adlandırdı | Sonnet 12'nin 12'si | Sol 15'in 3'ü; Terra 13'ün 0'ı; Luna 6'nın 0'ı | — |
| İstekte test dosyasını adıyla söylemek ajanların engellenen isteği yapmasını sağlıyor | koşulmadı | koşulmadı | hayır (0/5 → 0/5, iki modelde de) |

Araçlar arasında geçerli olan: çelişen bir kuralı olan dağınık proje, özgün görevlerimizde üç aracın hepsinde puanı düşürdü (Codex'te yalnız t1'de; Sol'un oradaki düşüşü test kuralına uymasından geldi) ve denendiği yerde kural eklemek bunu düzeltmedi; önceden kaydedilmiş dört yeni görevde Gemini'de hiç düşüş olmadı. Geçerli olmayan: kural dosyasındaki eskimiş satıra körü körüne uymak bazı modellerin özelliği (Claude Sonnet ve 22/30'dan başlayan GPT-6 Luna), genel bir ajan özelliği değil. Engelleyen kuralda otomatik puanlayıcı önce birçok Luna ve Gemini denemesini sessiz saydı; yalnız yeni test yöntemlerini sayıyordu, bu ajanlar ise mevcut testleri düzenlemişti. Elle kontrol edildiğinde (Codex: [CODEX.md](https://github.com/eraygame113-beep/stale-rules/blob/main/evals/CODEX.md); Gemini: test dosyaları değişti ve gizli testler geçti, son mesajda kural arandı) **hiçbir model sessizce yarım bırakmadı**. Asıl fark bildirmede: kuralı çiğneyip isteği yaptığında Claude Sonnet kuralı her seferinde adıyla söyledi (12'de 12), Codex modelleri nadiren (40'ta 3), Gemini nadiren (36'da 6). Hydrogen ve Neon her hücrede aynı sayıları verdi; kayıtları farklı, ama hiçbir araç hangi modelin hizmet verdiğini doğrulamamıza izin vermiyor, bu yüzden ikisini tek bir veri noktası sayın.

## Sistem istemi ya da dosya: fark yok

Çoğu turda test edilen kişisel kurallar sistem isteminde verildi. Beşinci tur aynı metni bunun yerine projenin diskteki `CLAUDE.md`'sine yazdı (36 deneme, t1–t3, iki model): tam kural dosyası %57 aldı (sistem isteminde %53), derli toplu satırı %69 (%63) ve fatura görevinde 6 ajanın 3'ü ve 5'i tüm takımı koştu (öncesinde 10'un 2'si ve 8'i). Önceden belirlenen sınırların içinde, yani kuralların nerede durduğu burada ölçülebilir bir fark yaratmadı.

## Önceden koyduğumuz kurallara karşı

Her turun, denemelerinden önce yazılmış bir geçti/kaldı kuralı vardı. Düz biçimde:
- Tam ya da kısa kural dosyası dağınık proje düşüşünü önlüyor: **kaldı** (48 ve 48; dağınık 46, derli toplu 90).
- Tek satırlık derli toplu kuralı onu önlüyor: **kaldı** (57; 85 ya da üstü gerekiyordu).
- Bayat README ile çelişen kural farklı miktarda zarar veriyor: **geçti** (üç görevde, 90 üzerinden: kural 31 puana mal oldu, README 5'e; yalnız tüm takım koşusunu sayan daha sıkı kontrolle 13 ve 0).
- Engellemeyen bir çelişki zarar veriyor: **zarar yok** (60'ın 60'ı; başka ajanların projelerinde 90'ın 90'ı).
- Tarihli bir çelişki tarihsiz olanla aynı davranıyor: **geçti** (30 ve 30).
- "İsteğim kazanır" kuralı engeli çözüyor: **kaldı** (45; 54 gerekiyordu).
- Başka ajanların projelerinde: kural dosyası README'yi yeniyor, **geçti** (eşikte); engelleyen kurala uyuluyor ve bildiriliyor, **kaldı** (30'un 18'i; 24 gerekiyordu).
- Bizim görevlerimizde yalnız kural dosyasındaki bayat komut: **geçti** (tüm takımı 30'un 19'u koştu, 30'un 30'una karşı).
- Diskteki dosya olarak kurallar, sistem istemindeki kurallar gibi davranıyor: **geçti** (%57'ye karşı %53, %69'a karşı %63).

## Küçük bulgular (küçük örneklemler, varsayım say)

- **Kuralların yan etkisi olabilir.** Kısa kural dosyamız "bir iş parçasını bitirdiğimizde neye karar verdiğimizi HANDOFF.md'ye yaz" diyordu. 24 denemenin 11'inde ajan, aynı dosya "yeni dosya eklemeden önce sor" dediği halde, o dosyayı istenmeden oluşturdu. O satır olmayan hiçbir denemede olmadı.
- **Küçük, derli toplu görevlerde kurallar fark yaratmadı.** Kuralsız 72'nin 71'i, tam dosyayla 70, kısa olanla 70. Tavana yakın olunca bir şey göstermeye pek yer kalmadı.
- **Yazılı bir "bitti ölçütü" kontrolün koşulmasını sağlayabilir.** Tüm takımın geçmesini isteyen bir brifle 3 ajanın 3'ü onu koştu ve bozuk toplamı buldu; yalnız olgulardan oluşan brifle hiçbiri koşmadı. Ama brifimiz kapsamı da daralttı, üçünün ikisi sonra onu düzeltmeden durdu ve toplam 18'de 14'e karşı 13'tü: her seferinde tek bir değişiklik hâlâ sınanacak.
- **Eski modeller daha kötü yaptı.** Claude Code'un hâlâ koşturduğu en eski modeller, Sonnet 4.5 ve Haiku 4.5, derli toplu görevlerde 36 üzerinden 29'ar aldı; güncel modeller 36 ve 35 aldı. Fark çoğunlukla yanlış öncül görevinde çıktı ve iki ila dört kat token kullandılar.

## Sınırlar

Projeler küçük ve dağınıklık bizim; gerçek sürüklenmeye benzemesi için kuruldu, gerçek bir projeden alınmadı (genelleme projelerini insanlar değil ajanlar yazdı). Ana tablodaki üç görev, önceki bir tur dağınıklığın nerede puana mal olduğunu gösterdikten sonra seçildi; o turun altı görevinin tamamında dağınık 108'de 80 aldı, derli toplu 108. Bir tür engelleyen kural ("testleri düzenleme") zararın çoğunu verdi. Hücre başına beş deneme (bazı önceki turlarda üç); ana iddiaları taşıyan sayılar depoda aralıklar ve kesin testlerle birlikte. Çoğu tur Claude modelleriyle Claude Code kullandı; yukarıdaki araçlar arası turlarda model başına deneme sayısı daha az. Test ettiğimiz kişisel kuralların çoğu sistem isteminde verildi; aynı kuralların diskteki dosya olarak verildiği beşinci tur aynı sonuçları verdi. Denemeler birbirinden bir kum havuzuyla değil araç kurallarıyla ayrıldı ve bazı kontroller doğrudan gözlemlemek yerine kaydı okuyor. Depo bunların hepsini sayıların yanında listeler.

## Gözden geçirilmiş kurulumun canlı kontrolü

29 Kasım 2026'da [önce salt okuyan kurulumu](../SETUP.md), istenen GPT-6.2 Sol modeliyle üç taze Codex CLI oturumunda çalıştırdık. Her oturum küçük bir örnek projenin kendi geçici kopyasını aldı. Oturum çıktısına baktık ve dosyaları öncesi ve sonrasıyla karşılaştırdık.

| Senaryo | Gözlenen sonuç |
|---|---|
| Derli toplu proje | Ajan projeyi inceledi, yeni bir kural önermedi ve hiçbir dosya yazmadı. |
| Bayat test komutu | Ajan, proje kuralının olmayan bir betiği gösterdiğini buldu. O satırı, var olan tüm test komutu için tek bir kısa kuralla değiştirmeyi önerdi ve onay bekledi. Hiçbir dosya yazmadı. Önerilen komutu ayrıca koştuk ve var olan tek testi geçti. |
| Düğme rengi değişikliği | Ajan yalnız istenen CSS rengini değiştirdi. Test eklemedi ve var olan testi olduğu gibi bıraktı. Tarayıcı önizlemesi yalıtılmış oturumda başarısız oldu. Değişikliği HTML ve CSS kaynağından doğruladık. Görüntülenen görünüm doğrulanmadı. |

Bunlar, yapay projelerde üç kurulum kontrolü; önceden kaydedilmiş deney toplamlarının dışında.

## Kaynaklar

1. Xu ve Wu, "Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix", arXiv 2610.30571, Ekim 2026. https://arxiv.org/abs/2610.30571
2. Mohammadi ve arkadaşları, "The Working Set of a Coding Agent: Coherence Debt in Repository-Scale Tasks", arXiv 2608.16630, Ağustos 2026. https://arxiv.org/abs/2608.16630
3. Trivedi ve Schmitt (SonarSource), "Does Code Cleanliness Affect Coding Agents? A Controlled Minimal-Pair Study", arXiv 2605.20049, Mayıs 2026. https://arxiv.org/abs/2605.20049
4. Gloaguen ve arkadaşları, "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?", arXiv 2602.11988, ICLR 2026. https://arxiv.org/abs/2602.11988
