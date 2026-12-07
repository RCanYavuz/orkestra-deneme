# Komut envanteri

Ajan ve CLI araçlarının giriş durumu, model seçimi ve başsız (headless) çalıştırma
komutlarının envanteri. Yalnızca doğrulanmış bilgi yazılır; denenmemiş her hücre
"denenmedi" olarak kalır.

| Araç | Giriş durumu | Model seçimi | Başsız komut | Sonuç | Tarih |
| --- | --- | --- | --- | --- | --- |
| Claude Code | girişli | denenmedi | `claude -p` (kota düşer) | denenmedi | denenmedi |
| Codex | ChatGPT ücretsiz hesapla girişli (Lenovo; Asus ayrı, denenmedi) | gpt-6-luna (varsayılan; seçim denenmedi) | `codex exec --sandbox read-only "<istem>"` | çalışıyor, limit hatası yok, çağrı başı ~4.100 token | 2026-12-07 |
| agy | Google hesabıyla girişli (Lenovo, sürüm 1.1.21; Asus 1.1.13, giriş denenmedi) | `--model <id>`; modeller `agy models` ile listelenir (Gemini 4 Neon/Carbon/Hydrogen, Orchestrator'lar, Claude Opus 5.5, Claude Sonnet 5.5) | `agy -p "<istem>" --model <id> --print-timeout 2m` | çalışıyor (basit istem, çıkış 0); limit ölçülmedi | 2026-12-07 |
| gh | girişli (Lenovo, keyring; kapsam gist, read:org, repo, workflow) | uygulanmaz | gh komutları doğrudan çalışır | `pr create`, `pr checks`, `pr merge` çalıştı | 2026-12-07 |
| Copilot Student | denenmedi | denenmedi | denenmedi | denenmedi | denenmedi |

## Notlar

- `codex exec` onay isteyemez; read-only'de bile komut çalıştırma reddedildi. Dosya içeriği stdin ile verilince çalıştı.
- PowerShell pipe'ı Türkçe karakterleri bozuyor (sonuç etkilenmedi).
- agy etkileşimli oturumunun varsayılan modeli Claude Opus 5.5 (low); oturum içinden komut verirsen Opus turu da harcanır. Başsız testi düz PowerShell'de yap.
- `agy models` bilgi mesajını stderr'e yazar; PowerShell çıkış kodu 1 gösterir ama liste eksiksizdir.
- agy için `--dangerously-skip-permissions` kullanılmaz.
