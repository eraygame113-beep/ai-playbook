# Maliyet: token para ve kotadır

- **API fiyatı ve plan kotası ayrı bütçelerdir.** İş başına dolar rakamları ([ders 8](08-many-agents.md)) API'den gelir; abonelikte harcadığın 5 saatlik ve haftalık sınırındır. En iyi ölçü kendi ölçündür: sonucun ne sıklıkla kabul edildiği, ne bedelle, senin türden işte.
- **Her araçta aynı basamaklar** (Kasım 2026; her firmanın kendi rol tarifine göre kabaca bir eşleşme, kıyaslama değil; adlar değişir, basamaklar değişmez):

  | İş | Claude | OpenAI |
  |---|---|---|
  | En zor, uzun, yanlışsa pahalı | Fable | Astra |
  | Yöneten ve yargılayan, çoğu zaman | Opus | Sol |
  | Kapsamı net gündelik iş | Sonnet | Terra |
  | Alt ajanlar: araştırma, okuma, mekanik iş | Haiku | Luna |

  Ucuz modeller daha dar brif ister: bazıları gevşek talimatı kötü izler, bu yüzden tam bir kapsam ve çıktı biçimi ver ([istem](../prompts/subagent-brief.md)).
- **Modeli işe göre seç.** Claude Code'da `/model` oturumun modelini değiştirir; mekanik bir işten önce `/model sonnet` ya da `/model haiku` en ucuz alışkanlıktır. Mekanik iş sıkı brifle Haiku'ya, kod yazmak Sonnet'e, yargı Opus'a. En güçlü modeldeki yazanlarımız işçi başına 280-390 bin token yaktı; orta model aynı sonucu verdi.
- **Alt ajan bedava değil.** Çok ajanlı bir düzen tek ajanın kat kat fazlasına mal olabilir. Büyük, bağımsız, paralel işe kullan; birkaç araç çağrısıyla biten iş ana oturumda kalır.
- **"Çok düşün" yalnız metindir; kontrol efordur.** "Çok düşün", "titiz ol" ya da "devam et" gibi sözler ajanın yaptığı iş miktarını değiştirmez, "devam et" ise gereğinden fazla işe yol açar. Efor, kaç dosya okuyacağını ve neyi ne kadar kontrol edeceğini belirler; `max` sıradan işlerde gereğinden fazla düşünmeye eğilimlidir ([en iyi uygulamalar](https://code.claude.com/docs/en/best-practices)).
- **Modeli değil brifi düzelt.** Ucuz bir ajan hata yapınca sonraki ajanın brifine bir satır ekle. Daha iyi bir brif sorunu daha büyük bir modelden daha ucuza çözer.
