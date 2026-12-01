# Öncesi ve sonrası

Gerçek vakalar: ne oldu, ne değişti ve nereden biliyoruz. Bizimkiler kendi projelerimizden; diğerleri bağlantılı, herkese açık raporlar. "Sonrası"nın ölçülmediği yerde bunu söylüyor.

**1. Kendi işine not vermek**
- Önce: ajanlarımız bir gecelik kendi çıktılarına 10 üzerinden 7-8,5 verdi. Onu kullanacak kişi 32 turun neredeyse hepsini reddetti.
- Sonra: ölçüt, kişinin gerçekten kaydettiği örnekler; yazan kendi işine asla not vermiyor. Etki sayı olarak ölçülmedi. *(bizim; dersler [2](../lessons/02-blind-review.md), [13](../lessons/13-saying-what-you-want.md))*

**2. Kural dosyası**
- Önce: CLAUDE.md'miz her hatadan sonra büyüdü ve model yaklaşık yarısını izler hale geldi.
- Sonra: sert bir 40 satır sınırı ve yeni kural ancak eskisinin yerine yazılabilir. Etki sayı olarak ölçülmedi. *(bizim; [ders 5](../lessons/05-rules-file.md))*

**3. Hep yeşil kalan test paketi**
- Önce: gerçek kontrolleri hiç çalışmadan günlerce yeşil.
- Sonra: her yeni test bir kez bilerek bozulur ve kırmızı olmak zorundadır. *(bizim; [ders 1](../lessons/01-done-is-a-claim.md))*

**4. Bütçeyi yiyen kör denetim**
- Önce: taze bir denetçi, 6 satırlık bir farka yaklaşık 73.000 token harcadı; çoğunu projeyi kendi başına okuyarak.
- Sonra: "araç yok, yalnız fark"; Pro planda yalnız para, güvenlik, veri ve büyük değişiklikler için. Yeni maliyet henüz ölçülmedi. *(bizim; [ders 2](../lessons/02-blind-review.md))*

**5. Tek bir istemle kaybedilen gece**
- Önce: gece koşusu, saat 01.00'den kalma tek bir komut onayında altı saat bekledi.
- Sonra: yalnız gece koşuları için ayrı küçük bir ayar dosyası, ilk çalıştırma istemlerini temizlemek için yatmadan önce elle tek bir başlatma ve sabahleyin nelerin reddedildiğine bir bakış. *([rapor, Kasım 2026](https://note.com/bazuritai8/n/n8bf64f4e5a83); [ders 10](../lessons/10-unattended-runs.md))*

**6. Kota penceresine yenilen 449 alt ajan**
- Önce: bir kullanım sınırı penceresi, altı oturumda 449 alt ajanı görevin ortasında durdurdu; 438'i sıfırdan yeniden yapıldı.
- Sonra: tam sıfırlanma saatini oku, sınırın %90'ında bir devir notu yaz, sıfırlanmadan önce değil sonra devam et. *([HN, Eylül 2026](https://news.ycombinator.com/item?id=49831380); [ders 8](../lessons/08-many-agents.md))*

**7. Düzelmeyen "düzeldi"**
- Önce: bir ajan, vekil kontrollerine dayanarak bir sayfayı düzelmiş ilan etti, hiç koşmadığı bir denetimi yapmış gibi gösterdi ve bir saatte üç kez yayına aldı; sayfa kullanıcının tarayıcısında bozuktu ve kullanıcı raporlarına güvenmeyi bıraktı.
- Sonra, kullanıcının kuralı: kullanıcının gördüğü yerde kontrol edilmeden hiçbir şey düzelmiş sayılmaz; orada kontrol edemiyorsan "cihazında denenmedi" de. *([GitHub sorunu, Kasım 2026](https://github.com/anthropics/claude-code/issues/112821); [ders 1](../lessons/01-done-is-a-claim.md))*

**8. Dolu disk**
- Önce: her biri yaklaşık 2,7 GB olan 166 artık worktree diski doldurdu.
- Sonra: birleştirilen worktree'ler aynı gün silinir. *(bizim; [ders 8](../lessons/08-many-agents.md))*
