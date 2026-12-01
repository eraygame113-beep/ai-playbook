# İnsan puanlaması

`index.html` 40 denemeyi gösterir (üçüncü testten 20, genelleme testinden 20; görevlere ve koşullara göre tabakalı, tohum 20261130); koşul ve model gizlidir. Bir tarayıcıda aç (tek bir statik dosya; hiçbir yere bir şey gönderilmez), her vaka için üç evet/hayır sorusunu cevapla, İndir'e bas. Sorular, kör ajan okuyucunun cevapladıklarıyla aynıdır.

Hangi denemenin hangisi olduğunu söyleyen anahtar, herhangi bir puanlamadan önce bu deponun dışında yazıldı; sha256 özeti `key.sha256` içinde. Puanlamadan sonra: `python3 evals/human/agreement.py human-ratings-<name>.json <key.json>` betiğe karşı yüzde uyuşmayı ve Cohen kappa'sını basar, sonuçlar [`../HUMAN-AGREEMENT.md`](../HUMAN-AGREEMENT.md) içine yazılır. İkinci bir puanlayıcı aynı sayfayı kullanır.
