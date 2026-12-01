# Çok ajan: ne zaman bölmeli, paralel çalışmak

Aynı anda on ajan çalıştırmak verimli hissettirir. Çoğu zaman tek bir oturum aynı işi daha ucuza ve daha az hatayla yapar. Anthropic kendi çok ajanlı araştırma sistemini bir sohbetin kabaca 15 katı token olarak ölçtü ([2025](https://www.anthropic.com/engineering/multi-agent-research-system)).

**Tek oturum ne zaman doğru**
- İş birkaç adımda biter, adımlar birbirine bağlıdır ya da değişiklikler aynı birkaç dosyadadır (paralel yazanlar çakışırdı).
- İhtiyaç duyduğu bağlam zaten senin oturumunda. Bir alt ajan çoğunlukla konuşmanı görmez (bazı araçlar konuşmayı devralan bir tane başlatabilir; denetim için boş başlat) ve her brif biraz ayrıntı düşürür.

**İşi ne zaman böl**
- Parçalar gerçekten bağımsızdır: farklı klasörler, farklı sorular, hiçbirinin diğerinden ihtiyacı yok.
- İş gürültülüdür (uzun kayıtlar, geniş aramalar) ve ana oturumunu doldurur. Bir alt ajan okusun ve on satır döndürsün.
- Yazmamış bir yargıca ihtiyacın var. Küçük işlerde bile yapmaya değer tek bölme budur ([ders 2](02-blind-review.md)).

**Hangi model yönetir**
- **Çoğu zaman Opus yeter; iş netse Sonnet yeter.** Anthropic'in kendi rakamları, bir kodlama ölçütünde çözülen görev başına: Sonnet 0,11 $ ile %87,6, Opus 0,22 $ ile %92,8. Daha zor bir kümede Fable yüksek eforda %96,3 için 1,39 $ tuttu, Opus çok yüksek eforda %96,5 için 0,75 $ ([Anthropic](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)). Anthropic'in önerdiği başlangıç noktası orta eforda Opus.
- **En güçlü model, hatanın pahalı olduğu uzun ve zorlu iş içindir.** Onu sıradan işlerde koşmak çoğunlukla kotayı yakar: Pro planında en güçlü model, planının kullanımından ayrı ödenir.
- **İşçiler bir sınıf aşağıdan.** Tek bir bağlam penceresinden büyük işlerde, yöneticinin bir model altındaki alt ajanlar ölçülebilir bir kayıp olmadan yaklaşık üçte bir daha ucuza geldi; tek oturuma sığan işte ise daha düşük eforda tek bir oturum öne geçti ([Anthropic](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)).
- **Ama zayıf işçi kanıtı kaybeder.** Kasım 2026'da yapılan bir çalışmada, kanıtı kendileri okuyan güçlü yönetici ajanlar sahte bir kaydı neredeyse hiç kabul etmedi (180'de 1 ve 180'de 0). Daha zayıf bir alt ajanın raporuna güvenince 180'de 20 ve 44 kez kabul ettiler: alt ajan bilginin nereden geldiğini düşürmüştü. Özgün kaynağı gören bir denetçi hataları sıfıra indirdi ([makale](https://arxiv.org/abs/2611.17520)). Önemli olan her şey için yöneticinin kaynağı kendisi okumasına izin ver.
- **Daha fazla paralel ajan az şey katar.** Başka bir çalışma, paralel alt ajanların gizli test geçme oranını yalnız 1-5 puan artırdığını, bunun da tek ajanın 3,8 katına kadar maliyetle geldiğini buldu ([makale](https://arxiv.org/abs/2611.33893)).

**Bütçeye göre** (Kasım 2026)

| Planın | Yönetici | İşçiler | Atla |
|---|---|---|---|
| Tek Pro plan | Ana oturumda Opus; iş netse Sonnet | Okuma ve araştırma için Haiku alt ajanlar | Fable (Pro'da ek kredilerden ödenir), denetçi kurulları, çok sayıda paralel ajan |
| Max | Opus; hatanın pahalı olduğu uzun işte Fable | Sonnet yazar, Haiku okur | Sıradan işte Fable |
| API, token başına ödeme | Kendi işinde çözülen görev başına maliyette kazanan hangisiyse o | Yöneticinin bir altındaki model | İstem önbelleğini bozmak: önbellekteki girdi normal fiyatın 1/20 ile 1/40'ına gelir ([Anthropic](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)) |

**Bizde işe yarayan roller**
- **Ana oturum (orkestratör):** seninle konuşur, işi böler, brifleri yazar, sonuçları kontrol eder, karar verir. En güçlü model. Kendi fikirlerine not vermez.
- **Yazanlar:** orta model, klasör başına bir tane, her biri yazılı bir brifle ([istem](../prompts/subagent-brief.md)).
- **Mekanik işçiler:** en ucuz model, dar brif, kesin çıktı biçimi.
- **Kör denetçi:** taze ajan, yalnız fark.

**Neler ters gider**
- **Raporlar iddiadır.** Bir işçinin "hazır", "yeşil" ya da "yok" demesi sana ulaşmadan kontrol edilir. Ucuz araştırma ajanlarının 358 alıntısını yeniden kontrol ettiğimizde 315'i doğruydu; gerisi yanlış aktarılmış, sayfada yok ya da kaynaksızdı. Hiçbir şey uydurulmamıştı ama sekizde biri düzeltme gerektirdi.
- **Orkestratör kendi puanlarına güvenir.** Bir gece ajanlarımız 32 tur işi 10 üzerinden 7-8,5 puanladı; insan neredeyse hepsini reddetti. Ölçü, sıfatlarla değil örneklerle, sonucu kullanan kişidir.
- **Kota pencereleri alt ajanları işin ortasında öldürür.** Bir geliştirici altı oturumda kullanım sınırı penceresinin kestiği 449 alt ajan saydı; 438'i sıfırdan yeniden yapılmak zorunda kaldı ([HN, Eylül 2026](https://news.ycombinator.com/item?id=49831380)). İlerlemeyi gittikçe bir dosyaya yaz ve sıfırlanmadan önce değil sonra devam et.
- **Kötü sonuç kötü brif demektir.** Daha büyük modele geçmek yerine sonraki brife bir satır ekle.

**Paralel çalışmak**
- **Bir klasörde tek yazan.** Aynı çalışma ağacındaki iki ajan birbirinin dosyasını ezer. `git stash` worktree'ler arasında ortaktır; işimizi bu yüzden kaybettik.
- **Paralel işe başlamadan önce her ajanın hangi dosyalara dokunabileceğini listele.**
- **"Ana dala girdi" canlıda demek değildir.** Ana daldaki bir değişiklik henüz kullanıcının önünde değildir. İstek, ana dala girince değil yayına çıkınca kapanır.
- **Worktree disk yer.** Her biri yaklaşık 2,7 GB tuttu; 166 tanesi diskimizi doldurdu. Birleşenleri aynı gün sil.
- **Yalnız kendi dosyalarını commit et.** Bir depoda birden çok oturum varken çıplak `git commit`, başka bir oturumun indekste bıraktığı her şeyi de alır. Dosyaları adıyla yaz: `git commit -- file1 file2`. Bu rehberi yazarken başımıza geldi.

**Trenler: çok dal, tek iniş hattı**
Birkaç dal aşağı yukarı aynı anda bittiğinde darboğaz yazmak değil, indirmektir. Tren onları tek bir betikle birer birer indirir: ana dalın ucuna rebase, tam kontrolleri bir kez koş, ileri sar (fast-forward), sıradaki. Bizde bir iniş yaklaşık 13 dakika sürdü, yani on iki dal üç saat.
- **Değer:** çok sayıda bağımsız dal, yavaş tam test koşusu, tek ana dal.
- **Değmez:** bir iki dal, hızlı testler ya da aynı dosyalara dokunan dallar. Onları tek dal yap.
- **Yazanlar "hazır" demeden önce tam kontrolleri koşar.** Bir günde üç kırmızı iniş herkesin hattını tuttu.
- **Ağır koşular sırayla yapılır.** Her ajan testlerini aynı anda koşunca 3 dakikalık bir takım 13 dakika sürdü ve zaman aşımına uğradı.
- **Riskli dallar tek başına iner.** Para ve güvenlik değişiklikleri hiçbir şeyle aynı inişi paylaşmaz.
