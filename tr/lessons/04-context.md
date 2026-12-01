# Bağlam ve devir dosyası

- **Komutları bil.** `/context` pencereyi neyin doldurduğunu gösterir, `/compact` konuşmayı özetler, `/clear` sıfırdan başlatır, `/usage` limitinin ne kadarının gittiğini gösterir. Anthropic, uzun konuşmalar limitin gözle görülür bir payı olmaya başlayınca `/usage`a bakmayı öneriyor ([en iyi uygulamalar](https://code.claude.com/docs/en/best-practices)).
- **Pencereler artık büyük; risk, kaybolan şey.** Güncel modeller çok büyük bir bağlam penceresi tutuyor ve kendiliğinden özetliyor; bağlamın bitmesi nadir. Bir şeyin kaybolduğunun işaretleri: ajan zaten cevapladığın şeyi soruyor ya da bir kararı sessizce geri alıyor. Çözüm bir devir dosyası (aşağıda) ve iş değiştirirken `/clear`; uzun ve karışık bir konuşma da tazesinden daha kötü cevap verir.
- **Alt ajanlar bağımsızlık içindir, bağlam kazanmak için değil.** Anthropic'in tavsiyesi: işi bir alt ajana vermek "cevabı daha iyi yapmaz" ve bağlamın bitmesi nadirdir. Okuma gürültülüyse (uzun kayıtlar, geniş aramalar) ya da muhakemeni görmemiş bir denetçi gerekiyorsa kullan.
- **Eski oturumların bir kaynaktır.** "X'i düzelttiğimiz oturumu bul" ve "geçen sefer neyi beğendim, neyi beğenmedim" işe yarar ve baştan anlatmaktan kurtarır.
- **Bellek dizinini küçük tut, neyin önemli olduğuna ajan karar versin.** Claude'un otomatik belleği dizin dosyasının yalnız ilk 200 satırını yükler ([belgeler](https://code.claude.com/docs/en/memory)). Anthropic'in kendi çalışmasında, ajana "yalnız başarısızlıkları kaydet" gibi sabit bir kural vermek belleğin faydasının büyük kısmını kaybettirdi; neyin saklanmaya değer olduğuna ajanın kendisinin karar vermesi daha iyi çalıştı ([Anthropic, Kasım 2026](https://www.anthropic.com/research/components-of-agent-memory)).

## Devir dosyası

Bir konuşma hafıza değildir. Özetlendiğinde, temizlendiğinde ya da ertesi gün yeniden başladığında, yalnız sohbette yaşayan kararlar kaybolur ve ajan senin zaten cevapladığın şeyi tekrar sorar. Bir dosya bunun çoğunu çözer.

- **Ne girer:** alınmış kararlar (tarihi ve kimin sözü olduğuyla), açık istekler, sıradaki adım ve her şeyin nerede olduğu. Yapılanların günlüğü değil; o iş için git geçmişi var.
- **Ne zaman yazılır:** bir iş bloğunun sonunda, `/clear`'dan önce, bir ajanı geceye tek başına bırakmadan önce ve kullanım sınırına yaklaşınca. "Devri güncelle, sonra temizleyeceğim" bir günde alışkanlık olur.
- **Ekleme, değiştir.** Biten işler dosyadan çıkar; yeni bir karar, aynı gün içinde eskisinin yerine geçer. Yalnız büyüyen bir devir, kimsenin okumadığı uzun bir günlüğe dönüşür. Bizimkinin bir hook'un uyguladığı bir boyut sınırı var, bu yüzden sessizce büyüyemez.
- **Senin sözlerin, tarihli.** "Kullanıcı, 28 Kasım: lansmandan önce ödeme yok", sonraki bir oturumun bitmiş bir soruyu yeniden tartışmasını önler ve ikisi çeliştiğinde hangi sözün daha yeni olduğunu gösterir.
- **Taze oturum oradan başlar.** "HANDOFF.md'yi oku, sonra devam et" eksiksiz bir ilk mesajdır. İyi bir sayfa okuyan taze oturum, uzun bir geçmişi sürükleyen eskisini çoğunlukla yener.
- **Neden sadece özetletmiyoruz?** Özet kural dosyasını korur, yalnız sohbette yaşayan kararları düşürür. Birinden sonra ajanımız zaten cevapladığımız bir soruyu sordu. Dosya unutmaz.

Bir başlangıç noktası:

```text
# Devir (güncelleme 28 Kasım, 16:40)
Şimdi: neyin sürdüğü, bir iki satırda.
Sıradaki: hemen sonraki adım.
Karar: kullanıcı 27 Kasım: ...; kullanıcı 28 Kasım: ...
Kullanıcıyı bekleyen: ...
Her şey nerede: ana dosyalar ya da bağlantılar.
```
