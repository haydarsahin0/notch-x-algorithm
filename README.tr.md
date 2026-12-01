<div align="center">

# NOTCH X Algoritma Sistemi (`@haydarvibe`)

**[NOTCH (`$NTCH`)](https://notchprotocol.org) ve `@haydarvibe` için 0 maliyetli, açık kaynak X büyüme rehberi, `5–100 ★` bağımsız GitHub geliştirici radarı ve yapay zeka klişesi (anti-AI-slop) denetleyicisi.**

[English](README.md) · **Türkçe**

[![Growth Engine CI](https://github.com/haydarsahin0/notch-x-algorithm/actions/workflows/ci.yml/badge.svg)](https://github.com/haydarsahin0/notch-x-algorithm/actions/workflows/ci.yml)
[![Voice Lint: Sıfır AI Klişesi](https://img.shields.io/badge/Voice%20Lint-S%C4%B1f%C4%B1r%20AI%20Kli%C5%9Fesi-265941?style=flat-square)](scripts/voice_lint.py)
[![NOTCH Protokolü](https://api.notchprotocol.org/badge/haydarsahin0/notch.svg?theme=dark&v=2)](https://notchprotocol.org/#passport)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-0052FF?style=flat-square)](scripts/)
[![Maliyet: 0 TL](https://img.shields.io/badge/API%20Maliyeti-0%20TL-265941?style=flat-square)](playbook/DAILY_OPERATING_SYSTEM.md)
[![Lisans: MIT](https://img.shields.io/badge/Lisans-MIT-B3261E?style=flat-square)](LICENSE)

[**notchprotocol.org**](https://notchprotocol.org) · [**Ana Kontrat Reposu**](https://github.com/haydarsahin0/notch) · [**X'te @haydarvibe**](https://x.com/haydarvibe) · [**Gün 1 Uygulama Kaydı**](logs/day-01.md)

</div>

---

## Bu Repo Neden Var?

Yeni açılan kripto ve indie geliştirici hesaplarının %99'u aynı hatadan dolayı X'te sıfır etkileşim alır: takipçisiz bir hesaptan *"Harika proje, hemen alın!"* diye yapay zeka kokan gaz tweet'leri atmak.

**`notch-x-algorithm`** tam tersi bir büyüme motorunu sistemleştirir (`Build. Test. Inspect. Share.` disiplini):

- **Spam değil, keşif:** GitHub'da gerçekten kod yazan, `5–100 ★` arasında aktif reposu bulunan (ve en büyük reposu `< 1.000 ★` olan) gelecekte büyüme potansiyelli geliştiricileri keşfeder ve parlatır.
- **70/30 Gerçek Dostluk Kuralı:** Günlük yanıtların %70'inde NOTCH adı ve linki hiç geçmez — sadece karşıdaki yazılımcının koduna/ürününe samimi, gerçek bir teknik yorum bırakılır. %30'unda konu doğal açıldığında proje paylaşılır.
- **Ana Tweet'te Sıfır Dış Link:** X algoritması dış linkli ana tweet'lerin erişimini kıstığı için linkler daima ilk kendi reply'ına bırakılır.
- **Anti-AI-Slop Denetimi:** [`scripts/voice_lint.py`](scripts/voice_lint.py) taslak tweet'lerdeki yapay zeka kelimelerini, uzun tireleri, emoji kirliliğini ve erişim kıran hataları otomatik yakalar.
- **0 TL Maliyet:** Ücretli X API'si kullanmaz; `gh api` ve X'in kendi gelişmiş canlı arama motoru (`within_time:1h`, `min_faves`) ile çalışır.

---

## Hızlı Kullanım

```bash
# 1. X hesabı açık, NOTCH şartlarına uyan 5 taze 5–100★ geliştirici keşfet
python3 scripts/scout_x_builders.py --limit 5

# 2. Son 1 saatte Base ve indie dev konularında en sıcak X aramalarını aç
python3 scripts/x_hot_radar.py

# 3. Tweet taslaklarını yapay zeka klişesi ve algoritma kurallarına göre denetle
python3 scripts/voice_lint.py --file logs/day-01.md

# 4. Geçmiş hamleleri analiz et ve hangi taktiği büyütüp hangisini keseceğini gör
python3 scripts/analyze_growth.py

# 5. Birim testlerini çalıştır
python3 -m unittest discover -s tests -v
```

---

## Depo İçeriği

| Yol | Amaç |
|---|---|
| [`playbook/VOICE_AND_ALGORITHM.md`](playbook/VOICE_AND_ALGORITHM.md) | `@haydarvibe` ses tonu, anti-AI-slop kuralları, X algoritma mekaniği ve profil dönüşüm rehberi |
| [`playbook/DAILY_OPERATING_SYSTEM.md`](playbook/DAILY_OPERATING_SYSTEM.md) | 25 dakikalık günlük uygulama listesi ve haftalık içerik ritmi |
| [`scripts/scout_x_builders.py`](scripts/scout_x_builders.py) | 0 TL GitHub → X yüksek potansiyelli geliştirici radarı |
| [`scripts/x_hot_radar.py`](scripts/x_hot_radar.py) | Son 1 saat Base & indie geliştirici sıcak tweet arama motoru |
| [`scripts/voice_lint.py`](scripts/voice_lint.py) | Tweet & reply insanilik / algoritma denetleyicisi |
| [`scripts/analyze_growth.py`](scripts/analyze_growth.py) | Kapalı döngü deney analizcisi (kazanan/kaybeden hamlelere göre strateji günceller) |
| [`memory/`](memory/) | Veriye dayalı hafıza ([`experiments.json`](memory/experiments.json) + [`LEARNINGS.md`](memory/LEARNINGS.md)) |
| [`logs/day-01.md`](logs/day-01.md) | Gün 1 hazır profil, sabitlenmiş tweet, 3 gizli proje vitrini ve 5 hedef geliştirici listesi |
