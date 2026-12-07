# Komut envanteri

Ajan ve CLI araçlarının giriş durumu, model seçimi ve başsız (headless) çalıştırma
komutlarının envanteri. Yalnızca doğrulanmış bilgi yazılır; denenmemiş her hücre
"denenmedi" olarak kalır.

| Araç | Giriş durumu | Model seçimi | Başsız komut | Sonuç | Tarih |
| --- | --- | --- | --- | --- | --- |
| Claude Code | girişli | denenmedi | `claude -p` (kota düşer) | denenmedi | denenmedi |
| Codex | ChatGPT ücretsiz hesapla girişli (Lenovo; Asus ayrı, denenmedi) | gpt-6-luna (varsayılan; seçim denenmedi) | `codex exec --sandbox read-only "<istem>"` | çalışıyor, limit hatası yok, çağrı başı ~4.100 token | 2026-12-07 |
| agy | girişsiz (sürüm 1.1.13) | denenmedi | denenmedi | denenmedi | denenmedi |
| gh | denenmedi | denenmedi | denenmedi | denenmedi | denenmedi |
| Copilot Student | denenmedi | denenmedi | denenmedi | denenmedi | denenmedi |

## Notlar

- `codex exec` onay isteyemez; read-only'de bile komut çalıştırma reddedildi. Dosya içeriği stdin ile verilince çalıştı.
- PowerShell pipe'ı Türkçe karakterleri bozuyor (sonuç etkilenmedi).
