# AGENTS.md

Bu dosya, depoda çalışan tüm insan ve yapay zekâ ajanları için **tek kural kaynağıdır**.
Diğer araç dosyaları (ör. `CLAUDE.md`) buraya atıf yapar; kuralları orada tekrarlama.

## Proje amacı

Orkestra'nın deneme deposu. Ajan iş akışlarını (kurallar, şablonlar, CI) küçük bir
Python projesi üzerinde denemek için kullanılır. Örnek uygulama: JSON dosyasına yazan,
komut satırından çalışan basit bir görev listesi (`src/todo/`).

## Kurulum ve komutlar

Python 3.14 ve [uv](https://docs.astral.sh/uv/) gerekir.

```bash
uv sync                       # bağımlılıkları kur
uv run pytest                 # testler
uv run ruff check .           # lint
uv run ruff format .          # biçimlendir
uv run ruff format --check .  # biçim kontrolü (CI'daki gibi)
uv run todo add "Süt al"      # uygulamayı çalıştır (add / list / done)
```

## Kurallar

1. **`main` dalına doğrudan yazma yok.** Her iş ayrı dalda yapılır, `main`'e yalnızca PR ile girer.
   Push ve PR açma işini insan yapar. → Ajan yalnız kendi iş dalını gönderebilir; PR açma ve birleştirme işini insan yapar.
2. **Gizli dosyalara dokunma.** `.env`, `.env.*`, `secrets/`, `~/.ssh/` ve benzeri dosyaları
   okuma, düzenleme, commit etme. Gizli bilgi koda veya loglara yazılmaz.
3. **Küçük adımlar.** Her commit tek bir mantıklı değişiklik içerir; büyük işi parçala.
4. **Her değişiklikte test.** Davranış değişikliği test ile birlikte gelir. Commit öncesi
   `uv run ruff check .`, `uv run ruff format --check .` ve `uv run pytest` geçmelidir.

## Kod stili

- Kod ve değişken adları İngilizce; yorumlar kısa ve Türkçe.
- Testler gerçek dosya yerine `tmp_path` (geçici klasör) kullanır ve hızlı çalışır.

## Belgeler

`docs/` altındaki şablonları kullan:

- `docs/spec.md` — yeni özellik tanımı
- `docs/karar-kaydi.md` — mimari / teknik karar kaydı
- `docs/devir-notu.md` — oturum veya iş devri notu
## Çalışma ilkeleri (karpathy-skills'ten uyarlandı)

- **Önce düşün:** varsayımını söyle; istek belirsizse kod yazmadan sor.
- **Sade tut:** yalnız isteneni çözen en az kodu yaz; istenmemiş özellik ve soyutlama ekleme.
- **Nokta değişiklik:** yalnız işin gerektirdiği satırlara dokun; çevredeki kodu kendiliğinden düzeltme.
- **Hedefle çalış:** işe başlamadan başarı ölçütünü belirle (ör. geçmesi gereken test) ve sonunda doğrula.
