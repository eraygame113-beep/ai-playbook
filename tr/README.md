<p align="center">
  <img src="assets/hero.png" alt="Kulenin tepesindeki bir insan “Tek satırlık bir düzeltmeydi” diye bağırırken küçük turuncu yaratıklardan oluşan bir deniz ona ulaşmak için üst üste yığılıyor" width="100%">
</p>

<h1 align="center">stale-rules</h1>

<p align="center"><b>Kural no. 1: eskimiş olanı sil.</b></p>

<p align="center"><b>YZ ajanlarıyla çalışmanın sana zor yoldan öğrettikleri; iki kez ödemeyesin diye yazıya döküldü.</b></p>

## Bir bakışta (1 Aralık 2026)

**Sınadığımız iddia:** bir kodlama ajanının başarısı, ona ne kadar çok kural verdiğinden çok, çevresindeki projenin ne kadar dağınık olduğuna bağlı. İsteğe ters düşen bir kuralı olan dağınık proje, denediğimiz her modelde puanı düşürdü ve kural şablonu bunu düzeltmedi.

Üç güncel modelde aynı dondurulmuş test ([nasıl çalışır](../evals/LIVE.md), İngilizce, her model 45 koşu, puan 3 üzerinden):

| Model | Düzenli proje | Dağınık proje | Dağınık + kural dosyası | Yalnız çelişen kural |
|---|---|---|---|---|
| Haiku 5.5 | 2,67 | 1,33 | 1,78 | 1,78 |
| Sonnet 5.5 | 2,78 | 1,44 | 1,44 | 2,00 |
| Opus 5.5 | 3,00 | 2,00 | 2,00 | 2,00 |

Tutanlar (önceden yazılmış tahminler): dağınıklık üç modelde de puanı düşürdü; çelişen kural, tek başına bayat dosyalardan üçünde de daha çok zarar verdi. Tutmayan: kural şablonu Sonnet ve Opus'ta dağınıklığı düzeltmedi, Haiku'da ise tahminimizin aksine 0,45 puan artırdı; bu gürültü olabilir. Hücre başına dokuz koşu ve bizim kurduğumuz küçük projeler var; bunu bir yön olarak oku, modeller arası sıralama olarak değil. Görevler ve geçti/kaldı kuralları koşulardan önce commit edildi, bütün transkriptler herkese açık. Tam yazı: [evals/FINDINGS.md](evals/FINDINGS.md).

Gerçek işlerinde bir kodlama ajanı (Claude Code, Codex) kullananlar ya da kullanmak üzere olanlar için; hep, aslında bitmemiş bir "bitti" alıyorlarsa. Gerçek bir vaka: bir ajan bir sayfayı düzeldi ilan etti, hiç koşmadığı bir denetimi yapmış gibi gösterdi ve bir saatte üç kez yayına aldı; sayfa kullanıcının tarayıcısında hâlâ bozuktu ([GitHub issue, Kasım 2026](https://github.com/anthropics/claude-code/issues/112821)). Bunu yakalayan alışkanlık: "son değişikliğinden sonra koştuğun kontrolü göster." Daha çok vaka, öncesi ve sonrasıyla: [examples/](examples/README.md).

**Önce şunu dene (5 dakika, herhangi bir YZ sohbeti, kurulum yok).** Kendi bir fikrini al. Bir sohbette sor: "Bence bu harika bir fikir. 10 üzerinden puan ver ve ona karşı en güçlü argümanı söyle." Yeni bir sohbette aynısını ilk cümle olmadan sor: "Bu fikre 10 üzerinden puan ver ve ona karşı en güçlü argümanı söyle." İki cevabı karşılaştır; tek bir çift bir ölçüm değil, bir gösteridir. Aradaki fark [ders 9](lessons/09-you-the-human.md); bu rehberin büyük kısmı o farkı kapatmakla ilgili.

## Ana sonucumuzu birkaç dakikada tekrarla

**Sonuç:** bayat ve birbiriyle çelişen talimatlar olan bir projede Claude ajanları derli toplu kopyadakinden çok daha düşük puan alıyor ve kısa bir kural dosyası bunu düzeltmiyor (diğer modeller farklı davranıyor; bkz. [FINDINGS](evals/FINDINGS.md)). İki kol da 9 üzerinden 9'un epey altında kalırsa sonucu tekrarlamışsın demektir; kollardan biri 8 ya da 9 alırsa bu bizi yalanlar, lütfen bize söyle. (Tabloda *kol*, "kural dosyasıyla" ya da "kural dosyasız" demektir; her satır bir görev; üç kontrol tablonun altında açıklanıyor.)

Bu sonuçların arkasındaki kısa yazı: [Türkçe](../article/tr.md) · [English](../article/en.md).

Ücretli bir Claude planı (Pro ya da üstü; ücretsiz planda Claude Code yok, [Anthropic'e göre](https://code.claude.com/docs/en/setup)), oturum açmış Claude Code, Python 3 ve macOS ya da Linux gerekir. Bu test betiği Claude Code'da çalışır; Codex tekrarlarımız `evals/run_codex.py` kullandı. Dersler her ajanla işe yarar.

```bash
git clone https://github.com/eraygame113-beep/stale-rules
cd stale-rules
python3 evals/try_rules.py templates/CLAUDE-short.md --messy --yes
```

Bu, bilerek dağınık bırakılmış bir projede üç küçük görevi, her birini denemede kullandığımız kısa kural dosyasıyla ve dosyasız koşar: Haiku'da 6 deneme, toplam yaklaşık 2-3 dakika (denediğimiz bir yeni başlayan, klonlama dahil 2 dk 18 sn sürdü); API fiyatlarıyla deneme başına bir ABD sentinin çok altında. İlerlemeyi, altında düz bir hüküm olan bir tabloyu ve kayıtları nereye kaydettiğini basar. Kendi kural dosyan olunca şablon yerine onu ver (`~/.claude/CLAUDE.md`). Bizim denemelerimizde bir kol bu dağınık görevlerde, kuralla da kuralsız da ortalama 9 üzerinden yaklaşık 4-6 aldı, derli toplu projede 9/9; hücre başına tek denemeyle bir iki puanlık fark gürültüdür. Ne çıkarsa çıksın tabloyu bir [tekrar raporuna](https://github.com/eraygame113-beep/stale-rules/issues/new?template=replication.yml) yapıştır (bir GitHub hesabı gerekir; tabloda yalnız model adları ve puanlar var, makinenden hiçbir şey yok).

## Başla

1. Bir kodlama ajanı kur. Biz [Claude Code](https://code.claude.com/docs) kullanıyoruz (ücretli bir Claude planı gerekir; Pro yeterli); Codex ve benzeri ajanlar aynı depoyu `AGENTS.md` üzerinden okur (aşağıda `claude` yerine `codex` çalıştır). Hiç terminal açmadın mı? Mac'te Cmd+Boşluk'a bas, "Terminal" yaz, Enter'a bas; aşağıdaki satırları tek tek yapıştır.
2. Bir terminalde:
   ```bash
   git clone https://github.com/eraygame113-beep/stale-rules
   cd stale-rules
   claude
   ```
3. Burada **"beni kur"** de. Ajan [kurulum rehberini](SETUP.md) izler. İznin olursa önce projeni okur ve ne bulduğunu söyler. Kısa bir kuralla çözülebilecek somut bir sorun bulursa önerdiği değişikliği gösterir ve ancak sen onaylayınca yazar.

Sonraki adımı bildiğinde ajanı kendi projende aç. Henüz projen yoksa bir dersle ve küçük bir alıştırmayla başlayabilirsin.

**Okumaya nereden başlamalı:** YZ ajanlarına yeniysen → ders 13, 1, 12. Her gün kullanıyorsan → 9, 4, 8. İnsanların göreceği bir şey yapıyorsan → 13.

## Dersler

| | Ders | Akılda tutulacak tek satır |
|---|---|---|
| 01 | [“Bitti” bir iddiadır, gerçek değil](lessons/01-done-is-a-claim.md) | Kontrolü son değişiklikten sonra kendin yeniden koş. |
| 02 | [Yazan kendi işine not vermez](lessons/02-blind-review.md) | Yalnız farkı gören taze bir ajan. |
| 03 | [Ajan ne zaman duracağını bilmez](lessons/03-simplicity.md) | İşe yarayan en küçük değişiklik; baştan yazmadan önce sil. |
| 04 | [Bağlam ve devir dosyası](lessons/04-context.md) | Kararlar bir dosyaya yazılır, sonra `/clear`. |
| 05 | [Kural dosyaları: kısası daha iyi çalışır](lessons/05-rules-file.md) | Kural, ancak aynı hata ikinci kez olunca. |
| 06 | [Token para ve kotadır](lessons/06-cost.md) | Modeli işe göre seç; modeli değil brifi düzelt. |
| 07 | [Güvenlik: bir ajan düzeninin ihtiyaçları](lessons/07-security.md) | Anahtarlar ajanın erişiminden uzakta; kurmadan önce oku. |
| 08 | [Çok ajan: ne zaman bölmeli](lessons/08-many-agents.md) | Yalnız bağımsız işi böl; bir klasörde tek yazan. |
| 09 | [Sen ve sana hak veren ajan](lessons/09-you-the-human.md) | İstediğin cevabı gizle; orada olmayan birine sor. |
| 10 | [Geceye bırakmak](lessons/10-unattended-runs.md) | Gitmeden önce her izni onayla. |
| 11 | [Ajanın panellerde gezinmesine izin vermek](lessons/11-web-panels.md) | Bir şey değişmeden önce eski değerleri kaydet. |
| 12 | [Ajan işi yaparken öğrenmek](lessons/12-learning.md) | Canlı anlatamıyorsan sayılmaz. |
| 13 | [Ne istediğini söylemek ve tasarım](lessons/13-saying-what-you-want.md) | Örneklere tepki ver; kim, ilk on saniye, tek eylem. |

Bilmediğin sözcükler: [sözlük](lessons/README.md#burada-geçen-sözcükler). Yanlış ya da eksik bir şey mi buldun? [Bize söyle](CONTRIBUTING.md).

## Söyleyebileceklerin

- **"Projemi kontrol et."** Projeni ve YZ düzenini okur, neyin dağıldığını tek sıralı sayfada verir. Hiçbir şeyi değiştirmez.

Gerçek vakalar, öncesi ve sonrasıyla: [examples/](examples/README.md).

**Rehber ajanın yaptığını değiştiriyor mu?** Claude Code, Codex ve Gemini'de 1.353 denemede test ettik, her görev denemelerden önce sabitlenerek. Kolay, temiz görevlerde kurallarımız fark yaratmadı. Asıl önemli olan şuydu: bayat ya da çelişen talimatları olan dağınık bir proje her araçta puanı düşürdü ve daha fazla kural eklemek bunu düzeltmedi. Ajanın kural dosyasındaki bayat bir satıra ne kadar sıkı uyduğu modele göre değişiyor; o yüzden kendi modelini dene. Ayrıntılar, sınırlar ve her kayıt: [evals/FINDINGS.md](evals/FINDINGS.md).

Kontrolü başka projelerde de kısayolla kullanmak istersen checkup'ı ayrıca kurabilirsin. [Ders 2](lessons/02-blind-review.md), taze bir denetimi ne zaman istemen gerektiğini anlatır. Kopyala-yapıştır brifler [prompts/](prompts/) içinde, isteğe bağlı örnekler [templates/](templates/) içinde.

---

<sub>Ajanlar geliştikçe bu derslerin bir kısmına gerek kalmayacak; alışkanlıklar (devir dosyası, ne istediğini söylemek, iddiaları doğrulamak) kalır. Kasım 2026. Dış kaynaklar tarihleriyle bağlanmıştır; biri yanlışsa ya da ölmüşse [bize söyle](CONTRIBUTING.md); model adları ve sınırlar her ay değişir, bu yüzden bilgiler tarih taşır. Ürün ya da şirket önerisi yok: onları bir modele sor. Anthropic ile bağlantısı yoktur; turuncu yaratıklar Claude'un maskotuna bir selamdır. Kısıtlı Mythos modeli hakkında: [MYTHOS.md](MYTHOS.md). Metin CC BY 4.0 (<a href="LICENSE">LICENSE</a>), kod MIT (<a href="LICENSE-CODE">LICENSE-CODE</a>).</sub>
