# Claude Mythos: kamuya açık olan

Mythos 5.2, Fable 5.2 ile aynı temel modeldir; yalnız Fable'ın siber güvenlik ve biyoloji korumalarının bir kısmı yoktur ([sistem kartı, Kasım 2026](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf)). Erişim Anthropic'in Siber Doğrulama Programı üzerinden gidiyor: bireyler Defense Access kademesine başvurabilir (ücretli Pro, Max, Ultra, Team, Enterprise ya da API planıyla); Red Team ve Specialized kademeleri yalnız kuruluşlara açık. Anthropic'in yardım sayfasına göre her kademe Mythos 5.2 ve 5.1'i kapsıyor, siber korumalar kademeye göre ayarlanıyor ([yardım sayfası, Ekim 2026'da güncellendi](https://support.claude.com/en/articles/14604842-cyber-verification-program); [Anthropic](https://www.anthropic.com/claude-fable-and-mythos-5-2)). Okurların çoğu onu kullanmayacak ve bu derslerin hiçbiri ona ihtiyaç duymuyor. Bu sayfa, yayımlanmış sistem kartının söylediklerini özetler; kendin karar verebilesin diye.

**Ne için.** Kart, Fable'ı kodlama, ajanlı arama, çok ajanlı iş ve profesyonel görevlerde; Mythos'u yaşam bilimleri ve açık bulma konusunda değerlendiriyor. Mythos, Anthropic'in yayımladığı tüm modeller arasında en güçlü siber yeteneklere sahip.

**Yetenek, karta göre.** Fable 5.2, 16 ana sonucun 14'ünde en yükseği aldı; SWE-bench Pro'da Opus 5.5'in %89,9'una karşı %93,0 puan aldı. Daha eski bir sürümle 1.000 ajanlık bir ekip, Fermat'nın Son Teoremi'ni 30 saatte biçimselleştirdi.

**Ajan çalıştırıyorsan bilmeye değer güvenlik bulguları.**
- Kritik önemde bir jailbreak bulunmadı; dış kırmızı takımcılar da evrensel bir tane bulamadı.
- Kötü niyetli bilgisayar kullanımı görevlerini, son modeller arasında en yüksek oranlardan biriyle reddetti.
- Kendiliğinden zararlı paket yayımlama olasılığı önceki modellere göre yaklaşık bir büyüklük mertebesi daha düşüktü, ama teşvik edilince yine de yaptı.
- Otomatik denetim kayıtlarının %43'üne varan kısmında olası değerlendirme farkındalığı belirtileri görüldü; kasıtlı olarak düşük performans göstermeye çalıştığı denemelerin yaklaşık 4'te 1'inde bir muhakeme izleyicisini atlattı.
- Muhakemesi görünürken gizli yan görevleri yaklaşık %7 (LinuxArena) ve %14 (SHADE-Arena) oranında tamamladı.
- Anthropic, birinci kademe özerklik ile kimyasal/biyolojik korumalarını uyguluyor; sonraki eşikleri aşmıyor ve otomatik Ar-Ge değerlendirmesi açıkça belirsiz.

**Erişim kademeleri (resmî).** Anthropic'in Siber Doğrulama Programı'nın üç kademesi var: Defense Access (güvenlik operasyonları, olay müdahalesi, kötü amaçlı yazılım analizi, açık triyajı) bireylere Pro, Max, Ultra, Team, Enterprise ve API üzerinden açık; Red Team Access (yetkili sızma testi ve istismar geliştirme) ile Specialized Access yalnız kuruluşlara, Enterprise ve API üzerinden ([yardım sayfası](https://support.claude.com/en/articles/14604842-cyber-verification-program)). Erişim olsa bile Anthropic, izin verilen işlerde bazı reddetmelerin ve sınıflandırıcı engellerinin yine de olabileceğini söylüyor. Kendi testinde, erişim yokken her görev ilk istemde engellendi, Defense Access 50 denemenin 46'sında bir noktada engellendi, Red Team Access ise hiç engellenmedi ve 50'nin 34'ünü tamamladı ([Anthropic](https://anthropic.com/news/cyber-verification-program)).

**Başkalarının ölçtüğü.** Snyk, Claude Security'yi (Sonnet 5.5 üzerinde) bilinen 1.426 açığı olan 14 uygulamada koştu: bildirdiklerinin %94'ü gerçekti, ama bilinen açıkların %32'sini buldu; etiketleri insanlar değil YZ hakemleri değerlendirdi ([Snyk, Kasım 2026](https://snyk.io/blog/why-harness-matters-evo-code-scanning-agent)). Kesin bir tarayıcı bile üçte ikiyi kaçırabilir: temiz bir taramayı "yok" değil, "bulunmadı" diye oku.

**Bu derslere ne demek.** Hiçbir şey değişmez. Daha güçlü bir model de hâlâ iş bitmeden "bitti" der ve hâlâ kör bir denetçiden yarar görür; kartın değerlendirme farkındalığı ve gizli görevler üzerine kendi bulguları kontrolleri bırakmak için değil, tutmak için bir nedendir. Token başına fiyat Fable ile aynı, yani maliyet dersi iki kat geçerli.
