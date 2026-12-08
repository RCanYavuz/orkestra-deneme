# Komut envanteri

Ajan ve CLI araçlarının giriş durumu, model seçimi ve başsız (headless) çalıştırma
komutlarının envanteri. Yalnızca doğrulanmış bilgi yazılır; denenmemiş her hücre
"denenmedi" olarak kalır.

| Araç | Giriş durumu | Model seçimi | Başsız komut | Sonuç | Tarih |
| --- | --- | --- | --- | --- | --- |
| Claude Code | abonelikle girişli (Lenovo); `ANTHROPIC_API_KEY` boş (2026-12-07'de doğrulandı) | `--model <ad ya da takma ad>`; haiku, sonnet, opus denendi, çalışıyor | `claude -p "<istem>" --model haiku --max-turns 1` (kota düşer) | çalışıyor (basit istem, doğru cevap); kota ölçülmedi | 2026-12-07 |
| Codex | ChatGPT ücretsiz hesapla girişli (Lenovo ve Asus; Asus'ta yalnızca giriş doğrulandı) | `-m <model>`; `-m gpt-6-luna` denendi, çalışıyor (varsayılan da gpt-6-luna) | `codex exec --sandbox read-only "<istem>"` | çalışıyor, limit hatası yok, çağrı başı ~4.100 token | 2026-12-07 |
| agy | Google hesabıyla girişli (Google AI Pro; Lenovo sürüm 1.5.25, 1.1.21'den kendiliğinden güncellendi; Asus'ta 1.1.13 görülmüştü, yeniden bakılmadı; Asus'ta da girişli ve `agy -p` çalıştı) | `--model <id>`; modeller `agy models` ile listelenir (Gemini 4 Neon/Carbon/Hydrogen, Orchestrator'lar, Claude Opus 5.5, Claude Sonnet 5.5); `--model gemini-4-neon-low` Asus'ta çalışıyor | `agy -p "<istem>" --model <id> --print-timeout 2m` | çalışıyor (basit istem, çıkış 0); limit ölçüldü, `/usage` ile görülür | 2026-12-07 |
| gh | girişli (Lenovo, keyring; kapsam gist, read:org, repo, workflow) | uygulanmaz | gh komutları doğrudan çalışır | `pr create`, `pr checks`, `pr merge` çalıştı | 2026-12-07 |
| Copilot Student | GitHub hesabıyla etkin, Student planı (10 Aralık 2027'ye kadar) | denenmedi | denenmedi | etkin; dahil kullanım 0 / 200 AI kredisi, ek kullanım kapalı ($0 bütçe); bulut ajanı Faz 3'te denenecek | 2026-12-07 |

## Notlar

- `codex exec` onay isteyemez; read-only'de bile komut çalıştırma reddedildi. Dosya içeriği stdin ile verilince çalıştı.
- PowerShell pipe'ı Türkçe karakterleri bozuyor (sonuç etkilenmedi).
- agy etkileşimli oturumunun varsayılan modeli Claude Opus 5.5 (low); oturum içinden komut verirsen Opus turu da harcanır. Başsız testi düz PowerShell'de yap.
- `agy models` bilgi mesajını stderr'e yazar; PowerShell çıkış kodu 1 gösterir ama liste eksiksizdir.
- agy için `--dangerously-skip-permissions` kullanılmaz.
- agy limitleri iki grupta: Gemini grubu ile Claude ve GPT grubu (Claude Opus 5.5, Sonnet 5.5). Her grubun haftalık ve 5 saatlik limiti var; gruptaki modeller paylaşır, harcama token maliyetiyle orantılı. `/usage` (takma ad `/quota`) gösterir; `/credits` G1 kredisini gösterir (bakılmadı). 2026-12-07 17:41, kalan oranlar: Gemini haftalık %98, 5 saatlik %97,99; Claude/GPT haftalık %92,22, 5 saatlik %84,45 (yanlışlıkla oturum içinde çalışan bir Opus turundan sonra).
- Öneri: agy adımlarında Gemini modelleri tercih edilir; Claude/GPT grubu daha kıt.

## Model seçimi (7 Aralık, Asus)

- `claude -p "..." --model haiku | sonnet | opus`: üçü de çalışıyor. Küçük çağrılar hafta kotasını ölçülebilir değiştirmedi (%66 → %66).
- `codex exec -m gpt-6-luna "..."`: çalışıyor, tek kelimelik görev yaklaşık 3,3–3,8 bin token. Onay isteyemez, sandbox salt okunur.
- `agy -p "..." --model gemini-4-neon-low`: çalışıyor.