# Geceye bırakmak: geceler ve uzun oturumlar

Söz şu: ajan sen uyurken çalışır. Olağan gerçek ise gece 00:14'te bir izin penceresinde durup yedi saat beklemiş olması. Geceleri ters giden şeylerin çoğu sıkıcı ve önlenebilirdir.

**Gitmeden önce**
- **Her izni bir kez tetikle.** İşin ihtiyaç duyduğu her aracı ve komutu sen başındayken çalıştır (bir test koşusu, bir tarayıcı adımı, hedef klasöre bir dosya yazma) ve bu proje için kalıcı olarak onayla, böylece projenin izin listesine girer. "Her şeyi" değil dar komutu (test komutunu) izin ver. Onay komutu kapsar, onun çalıştırdığını değil: test betiğin gece boyunca değişebiliyorsa onay artık neye dönüştüyse onu kapsar; bu yüzden gece için ayrı bir çalışma kopyası tercih et. Onaylanmamış tek bir pencere bütün geceyi tıkar: bir kişi koşusunun gece 1'den beri tek bir komut onayında altı saat takılı kaldığını gördü ([Kasım 2026](https://note.com/bazuritai8/n/n8bf64f4e5a83)).
- **Bilgisayarı uyanık tut.** Uyku, kapak kapanması ya da güncelleme yeniden başlatması oturumu bitirir. Gece için uykuyu kapat ve şarj aletini tak.
- **İşi sohbete değil dosyaya yaz.** Kısa bir görev dosyası: hedef, "bitti"nin ne demek olduğu, neye dokunulmayacağı, bütçe. Oturum özetlenir ya da yeniden başlarsa dosya yerinde durur.
- **Sınırları rakamla koy.** Ne kadar harcayabilir, fikir başına kaç deneme, ne zaman durur. "Maliyete dikkat et" bir sınır değildir. Başsız (headless) koşular için Claude Code'da `--max-turns` ve `--max-budget-usd` var; Anthropic'in koşu öncesi listesi şu: "bitti"nin ne demek olduğu, nasıl kontrol edileceği, neye dokunabileceği, üst sınırlar ve sonunda kimin imzaladığı ([en iyi uygulamalar](https://code.claude.com/docs/en/best-practices)).

**Çalışırken**
- **Gittikçe güncellenen bir durum dosyası.** Neyi bitirdi, neyle uğraşıyor, ne kaldı. Ölürse sonraki oturum sıfırdan değil bu dosyadan başlar.
- **Net bir durma işareti.** Herhangi bir nedenle durduğunda, durum dosyasının en üstüne STOPPED ve nedenini yazar. Sessizlik en kötü sonuçtur: "bitti" ile "çöktü"yü ayırt edemezsin.
- **Durup cevap bekleme.** En makul seçeneği alır, değiştirilebilir diye işaretler ve soruları sabaha toplar. Yalnız para, yayın ve geri alınamaz adımlar seni bekler.
- **Kotaya yaklaşınca güvenle dur** ([ders 6](06-cost.md)): mevcut küçük adımı bitir, kaydet, devri güncelle, dur.
- **Her bot ya da doğrulama uyarısında dur.** Bir web sitesi "robot musun" kontrolü, hız sınırı sayfası ya da olağandışı etkinlik uyarısı gösterirse koşu orada durur. Yeniden denemek hesabı işaretletir; sabah insan karar verir.

**Koşu tek bir bağlamdan uzunsa**
- **Tekrarlanan sıkıştırma bulanıklaştırır.** Bir gece ya da hafta sonu başına bırakılan bir orkestratör bağlamını doldurur ve kendini defalarca yeniden özetler. Bizim deneyimimizde, çok tur sonra ayrıntılar yumuşar: kararlar belirsizleşir, ajan çoktan çözdüğü şeyi yeniden kontrol eder. Bağlamı temizleyecek kimse yok.
- **Sıkıştırmak yerine devret.** Bir eşikte (örneğin bağlam çoğunlukla dolunca) orkestratör [devir dosyasını](04-context.md) günceller, nedeniyle birlikte STOPPED yazar ve biter. Sonra taze bir oturum tek satırla başlar: "HANDOFF.md'yi oku ve devam et." Yirminci bir özet yerine tek temiz sayfa alır.
- **Düğmeye küçük bir şey bassın.** Bu taze başlangıç otomatikleştirilebilir: STOPPED işaretini fark edip yeni bir başsız oturum başlatan küçük bir gözcü (en düşük eforda ucuz bir model ya da birkaç satırlık betik), örneğin `claude -p "HANDOFF.md'yi oku ve devam et"`. Yargı gerektirmez, bu yüzden neredeyse hiçbir şeye mal olmamalı.
- **Yalnız devir iyiyse işler.** Sonraki oturum devrin cevaplaması gereken sorular soruyorsa, ajanı değil devir şablonunu düzelt.

**Sabah**
- **Önce tek satırlık özet,** ayrıntı yalnız sorarsan: ne bitti, ne düştü, neyde kararına ihtiyaç var.
- **İddiaları kontrol et.** Gece "bitti" de hâlâ bir iddiadır ([ders 1](01-done-is-a-claim.md)). Üstüne inşa etmeden önce önemli olan tek kontrolü yeniden koş.
