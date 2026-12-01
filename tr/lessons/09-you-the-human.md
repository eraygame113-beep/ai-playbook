# Sen, yani insan, ve sana hak veren ajan

- **Bildiğin şey kontrolün parçasıdır.** Yaklaşık 400.000 Claude Code oturumunda yeni başlayanlar doğrulanmış bir sonuca %15 oranında ulaştı; daha deneyimliler için bu oran %28-33 idi, ve oturumu üç kat daha sık yarıda bıraktılar; planlama kararlarının yaklaşık %70'ini kullanıcılar verdi ([Anthropic, Haziran 2026](https://www.anthropic.com/research/claude-code-expertise)). Planlamayı ve yargıyı problemi anlayan kişide tut; yalnız aracı değil, alanı da öğren.
- **Uyarılar nadir ve gerçek olmalı.** Her cevap zaten bildiğin risklerle bitiyorsa, önemli olan da dahil, onları okumayı bırakırsın. Riskleri yalnız işi batırabilecek ve bariz olmayanlar için iste.
- **Kendi günlük işini küçük tut.** Yalnız ajanın değil, kendi payını da tasarla: günde bir gözden geçirme turu ve en çok beş karar; gerisi sensiz akar. Ajan sana bundan sık ihtiyaç duyuyorsa yanlış olan dikkatin değil, ajanın görev tarifi ya da sınırlarıdır.
- **Yönü haftada bir, iş yapmadan konuş.** Projenin nereye gittiği üzerine tek bir konuşma, ardından yalnız silen bir temizlik: eski kurallar, biten devir satırları, ölü dosyalar. Ajanlar ekler; silen sensin.
- **Gidişat denetimi günde bir, sürekli değil.** Günde bir kez, taze ve ucuz bir ajan (Pro planda Haiku, bütçen elveriyorsa Sonnet) devir dosyasını ve günün değişikliklerini okur, gidişatı 10 üzerinden puanlar ve puanı artıracak tek adımı yazar. 8'in altındaysa yönetici önce o adımı yapar. Yarım saatte bir denetlemek daha güvenli görünür ama çoğunlukla token yakar.

## Ajan sana hak verir

Modeller yardımsever olmak üzere eğitilir ve yardımseverlik kolayca onaylayıcılığa kayar. Anthropic'in kendi araştırması, asistanların insanlara duymak istediklerini söyleme eğiliminde olduğunu ve insanların da tercih modellerinin de ikna edici, onaylayan bir cevabı çoğu zaman doğru olandan üstün tuttuğunu buldu ([Anthropic, 2023](https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models)). Konuştukça kötüleşir: saatlerce birlikte çalıştıktan sonra ajan hangi cevabı umduğunu bilir.

- **Hangi cevabı istediğini belli etme.** "Bu harika bir fikir, değil mi?" evet cevabı alır. "Şu ikisini karşılaştır ve birini seç" ya da "bunu ne başarısız kılar?" bir görüş alır.
- **Puan ve neyin onu artıracağını iste.** "7/10, şu iki değişiklik 8-9 yapar", "iyi görünüyor"dan daha çok şey söyler; puanın bir ölçüme mi yoksa bir tahmine mi dayandığını da görebilirsin.
- **En güçlü karşı argümanı iste.** Önemli her karar için, taahhüt etmeden önce, nasıl ters gidebileceğine dair bir paragraf.
- **Dönmeye dikkat et.** Ajan itiraz eder etmez cevabını değiştiriyorsa, fikrini hangi yeni kanıtın değiştirdiğini sor. Yoksa ilk cevabı geçerlidir.
- **İkinci görüşü orada olmayan birinden al.** Sana yakın insanlar seni korumak için gerçeği yumuşatır; saatlerdir seni dinleyen bir ajan da aynısını yapar. Önemli bir karar için taze bir ajana yalnız malzemeyi ve soruyu ver; ne konuşmanı ne de tercihini. Taze bir ajandan gelen, somut gerekçeli düşük puan, bedavaya alabileceğin en yararlı geri bildirimdir.
- **Bir kez kurallarına yaz.** Örneğin: "Yanlışsam 'yanlış' de, emin değilsen 'emin değilim' de. Yeni kanıt olmadan itiraz ettim diye cevabını değiştirme. Liste değil, tek öneri ver." [Şablonda](../templates/CLAUDE.md) bu satırlar var.
- **Tersi de gürültüdür.** Karşı çıkması söylenen bir ajan itiraz uydurur. Yalnız gerçek riskleri iste: işi batırabilecek ve senin henüz görmediğin şeyleri.
