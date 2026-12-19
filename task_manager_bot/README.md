
## Komutlar

| Komut | Açıklama |
|---|---|
| `!add_task <description>` | Yeni görev ekler |
| `!delete_task <task_id>` | Görevi siler |
| `!show_tasks` | Tüm görevleri listeler |
| `!complete_task <task_id>` | Görevi tamamlandı olarak işaretler ve kutlama mesajı gönderir |
| `!celebrate <task_id>` | Tamamlanan görev için Reve API ile rozet/poster görseli üretip kanala gönderir |

## Kurulum

```bash
git clone <repo-url>
cd task_manager_bot
python -m venv venv
# Windows: venv\Scripts\activate   |   Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
```

`.env.example` dosyasını `.env` olarak kopyalayın ve doldurun:

```
DISCORD_TOKEN=discord_bot_tokeniniz
REVE_API_KEY=reve_api_anahtariniz
```

> Discord Developer Portal → Bot sekmesinde **Message Content Intent** seçeneğini açmayı unutmayın.

## Başlatma

```bash
python bot.py
```

## Testler

Testler her test için geçici (izole) bir SQLite veritabanı kullanır.

```bash
python run_tests.py
# veya
pytest -v
```

