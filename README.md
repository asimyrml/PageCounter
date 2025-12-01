# Page Counter + Upsonic AI Traffic Level

- Bu repo Upsonic şirketi için hazırlanmış bir **mülakat (case)** projesidir. Kamuya açık katkı veya lisans bilgileri içermez. Lütfen yalnızca mülakat amacıyla kullanın.

Bu proje, basit bir **sayfa görüntülenme sayacı** (page counter) uygulamasına örnek teşkil eden bir Django projesidir. Toplam görüntülenme sayısına göre Upsonic + lokal Ollama LLM'i kullanarak trafiği **LOW / MEDIUM / HIGH** olarak etiketler.

Önemli noktalar:
- Sayaç: Django model (SQLite) ile saklanır
- AI: Upsonic agent + Ollama LLM (lokal)
- UI metinleri: Türkçe
- Auth yok: Herkes aynı sayaca erişir

---

## İçindekiler

- [Özellikler](#özellikler)
- [Teknolojiler](#teknolojiler)
- [Gereksinimler](#gereksinimler)
- [Kurulum ve Çalıştırma](#kurulum-ve-çalıştırma)
- [Ollama & Upsonic Yapılandırması](#ollama--upsonic-yapılandırması)
- [Mimari Özeti](#mimari-özeti)
- [Geliştirme ve Özelleştirme Fikirleri](#geliştirme-ve-özelleştirme-fikirleri)
 

---

## Özellikler

- Her sayfa yenilemede sayaç 1 artar.
- Sayaç değeri `PageStat` modelinde tutulur.
- Upsonic agent, toplam tıklama sayısına bakarak trafiği `LOW`, `MEDIUM` veya `HIGH` şeklinde etiketler.
- UI'da gösterilen mesajlar kontrol altındadır; LLM'den dönen ham metin asla kullanıcılara gösterilmez.

---

## Teknolojiler

- Python 3.11 / 3.12
- Django 5.x
- Upsonic
- Ollama (local LLM)
- SQLite (varsayılan veritabanı)

---

## Gereksinimler

- Python 3.11 veya 3.12
- Git
- Ollama kurulu ve çalışır durumda olmalı: https://ollama.com
- `venv` gibi sanal ortam yönetimi tavsiye edilir

---

## Kurulum ve Çalıştırma

1) Depoyu klonlayın ve dizine girin:

```powershell
git clone https://github.com/asimyrml/PageCounter.git
cd django-ollama-counter
```

2) Sanal ortam oluşturun ve aktif edin:

Windows PowerShell:
```powershell
python -m venv venv
venv\Scripts\Activate
```

macOS / Linux (bash/zsh):
```bash
python -m venv venv
source venv/bin/activate
```

3) Bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```

4) Veritabanı migrasyonlarını uygulayın:

```bash
python manage.py migrate
```

5) (İsteğe bağlı) Süper kullanıcı oluşturun:

```bash
python manage.py createsuperuser
```

6) Geliştirme sunucusunu çalıştırın:

```bash
python manage.py runserver
```

7) Tarayıcıda http://127.0.0.1:8000/ adresine gidin ve sayaç sayfasını görün.

---

## Ollama & Upsonic Yapılandırması

- Ollama'yı kurduktan sonra, terminalde `ollama --version` komutunu çalıştırarak kurulumun doğruluğunu kontrol edin.
- Bu projede `llama3.2` modeli kullanılmıştır. Modeli indirmek için:

```bash
ollama pull llama3.2
```

- Modelin çalıştığını test etmek için:

```bash
ollama run llama3.2 "This is a test"
```

- Upsonic'un Ollama'ya bağlanabilmesi için `OLLAMA_BASE_URL` ortam değişkenini ayarlayın:

Windows PowerShell:
```powershell
$env:OLLAMA_BASE_URL = "http://localhost:11434/v1/"
```

macOS / Linux (bash/zsh):
```bash
export OLLAMA_BASE_URL="http://localhost:11434/v1/"
```

Bu değişkeni `runserver` komutunu çalıştırdığınız terminalde tanımlamanız yeterlidir.

---

## Mimari Özeti

- Model: `PageStat`
  - `total_hits`: Toplam görüntülenme sayısı
  - `updated_at`: Son güncelleme zamanı

- Service: `increment_page_view()`
  - Sayacı atomik olarak artırmak için kayıt üzerinde kilit kullanır (SELECT ... FOR UPDATE benzeri).

- View: `home`
  - Sayaç değerini artırır ve template'e `count`, `traffic_level`, `traffic_title`, `traffic_description` gönderir.

- Upsonic + Ollama:
  - Agent: `TrafficLevelClassifier`
  - Fonksiyon: `classify_traffic_level(total_hits: int) -> str`
  - LLM'e yalnızca `LOW`, `MEDIUM`, `HIGH` sözcüklerinden birini döndürmesi yönlendirilir; dönen yanıt normalize edilip yalnızca bu etiketler kullanılır.
  - Hata veya beklenmeyen cevap durumunda varsayılan `MEDIUM` değeri kullanılır.

---
