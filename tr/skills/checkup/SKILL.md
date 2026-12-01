---
name: checkup
description: Mevcut projenin YZ düzenini ve ajanların geride bıraktığı dağınıklığı salt okur olarak kontrol eder - şişmiş kural ve devir dosyaları, tekrarlanan ya da bayat kurallar, kimsenin silmediği fazlalıklar, düşemeyen testler, riskli izinler ve açıkta kalan sırlar. Kanıtlı ve her bulgu için düzeltmeli tek, sıralı bir sayfa. Hiçbir şeyi değiştirmez. Kullanıcı projesini ya da YZ düzenini kontrol etmeyi ya da denetlemeyi istediğinde kullan. Raporu, okuduğun proje klasörünün adını söyleyerek başlat.
---

# Proje check-up'ı

Ajanlar ekler, nadiren siler. Haftalar içinde proje dağılır: kural dosyaları büyür, devir notları birikir, eski taslaklar ve ölü kod kalır, testler test etmeyi bırakır. Bu projenin nerede dağıldığını bul. Yalnız oku; neyin düzeleceğine kullanıcı karar verir.

## Sınırlar
- Düzenleme, silme, taşıma, commit, kurulum ya da ağ çağrısı yok.
- Sır dosyalarını (`.env*`, `*.pem`, `*.key`, `credentials*`, `id_rsa*`, `.npmrc`, `.netrc`) ya da kişisel veri dökümlerini (`.csv`, `.sql`, `.db` dışa aktarımları) açma; yalnız adlarını listele. Bir yerde anahtar değeri görürsen dosya ve satırı bildir, değeri asla.
- `node_modules`, `.git`, `dist`, `build`, `vendor` ve sanal ortamları atla.
- Her bulgunun kanıtı olmalı (dosya ve satır ya da senin yaptığın bir sayım). "Bulgu yok" geçerli bir sonuçtur. Uydurma tasarruf ya da yüzde yok.

## Bakılacaklar
1. **Kural dosyaları** (her düzeyde `CLAUDE.md`, `.claude/rules/`, `AGENTS.md`, projedeyse kullanıcının bellek dosyaları): satır sayısı (Anthropic'in tavsiyesi 200'ün altı), aynı kuralın iki yerde olması, çelişen kurallar, artık var olmayan yollar ya da araçlar, her oturum yüklenen tek seferlik talimatlar, kuralların içindeki tarih ve geçmiş, istisnası olan şeyler için HER ZAMAN/ASLA kullanımı.
2. **Devir ve notlar:** boyut ve yaş, bitip de hiç silinmemiş maddeler, aynı işi yapan birden çok dosya.
3. **Dağınıklık:** taslaklar ve kopyalar (`old`, `v2`, `backup`, `copy`, `final`), git'te izlenen üretilmiş çıktılar ya da büyük ikili dosyalar, hiçbir şeyin başvurmadığı dosyalar (kullanılmıyor demeden önce arama yap), birleşmiş dallar ve artık worktree'ler (`git branch --merged`, `git worktree list`).
4. **Testler:** hiçbir kontrolü olmayan testler, başarısızlığı yok sayan bir `try`/`except` ya da `catch` içinde yutulan kontroller, atlanmış ya da tek başına koşturulan testler, testleri üretimden gevşek yapan bayraklar, piksel ya da birebir metin sabitleyen kontroller.
5. **Güvenlik:** git'te izlenen, sır gibi görünen dosya adları (hiç `.gitignore` var mı diye de bak), her komuta izin veren ya da izin sorularını atlayan ayarlar (ayar dosyası commit edilmişse daha kötü, çünkü onu klonlayan herkes bunları devralır), ağa çıkan hook'lar, bilinmeyen kaynaktan MCP sunucuları ya da skill'ler, veri dosyalarının içine gizlenmiş ajana yönelik talimatlar.

## Rapor (kullanıcının dilinde, tek sayfa)
- Tek satır: projenin en büyük dağınıklığı, sade sözcüklerle.
- Bedele göre (neyi bozuyor ya da neyi boşa harcıyor) sıralı bulgular; izlenen bir sır her zaman en başa gelir. Kanıtının ne olduğunu söyle: git'te izlenen, sır gibi görünen bir dosya adı "şüpheli sır"dır (dosyayı açmadın), doğrulanmış bir sızıntı değil; yalnız okumana izin verilen bir dosyada görülen anahtar değeri doğrulanmış sayılır. Kanıt, neden önemli olduğu tek cümleyle, düzeltme. Bir kez bile commit edilmiş bir sırrın düzeltmesi anahtarı sağlayıcısında değiştirmektir: dosyayı silmek onu git geçmişinde bırakır.
- Sağlam görünenler, kısaca.
- Bakamadıkların.
- Okurken fark ettiğin gerçek hatalar ayrı kısa bir listeye girer; bunlar dağınıklık değil, ve burada düzeltmezsin.
- Sonda düzeltmeleri uygulamayı öner. Bir şey silmek kullanıcının evetini gerektirir, dosya dosya ya da listelenmiş tek bir parti olarak, ve geri alınabilsin diye ayrı bir commit'e girer.
