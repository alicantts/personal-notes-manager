# Personal Notes Manager

A modular, command-line Python application for managing daily tasks, shopping lists, and personal reminders.

The application supports **Turkish and English** and stores user data locally.

# Not Defteri (Personal Notes Manager)

Günlük görevleri, alışveriş listelerini ve kişisel hatırlatmaları yönetmek için geliştirilmiş modüler, komut satırı tabanlı bir Python uygulaması.

Uygulama **Türkçe ve İngilizce** dil desteğine sahiptir ve kullanıcı verilerini yerel olarak saklar.

---

## Features / Özellikler

- **Task Management:** Add, view, complete, delete, and clear completed tasks.
- **Shopping List Management:** Add, view, mark items as purchased, delete items, and clear purchased items.
- **Reminder Management:** Add, view, and delete personal reminders.
- **Bilingual Support:** Choose between Turkish and English when starting the application.
- **Data Persistence:** Store tasks and shopping items in JSON files and reminders in plain text files.
- **Automatic Data Initialization:** Automatically create the required data directory and files if they do not exist.
- **Duplicate Prevention:** Prevent duplicate task and shopping item entries.
- **Data Protection:** Create backup files when invalid JSON data is detected.
- **Input Validation:** Handle invalid menu choices and item numbers.
- **Automated Testing:** Test application functionality using pytest.

### Özellikler

- **Görev Yönetimi:** Görev ekleme, görüntüleme, tamamlama, silme ve tamamlanan görevleri temizleme.
- **Alışveriş Listesi Yönetimi:** Ürün ekleme, görüntüleme, alınan olarak işaretleme ve silme.
- **Hatırlatma Yönetimi:** Kişisel hatırlatmalar ekleme, görüntüleme ve silme.
- **İki Dilli Kullanım:** Uygulama başlangıcında Türkçe veya İngilizce seçimi.
- **Veri Saklama:** Görev ve alışveriş verilerini JSON, hatırlatmaları metin dosyalarında saklama.
- **Otomatik Dosya Oluşturma:** Gerekli klasör ve dosyaları otomatik oluşturma.
- **Tekrarlı Kayıt Kontrolü:** Aynı görev veya alışveriş ürününün tekrar eklenmesini önleme.
- **Veri Koruması:** Geçersiz JSON verileri tespit edildiğinde yedek dosya oluşturma.
- **Girdi Kontrolü:** Geçersiz menü seçeneklerini ve öğe numaralarını kontrol etme.
- **Otomatik Test:** pytest ile uygulama fonksiyonlarını test etme.

---

## Technologies Used / Kullanılan Teknolojiler

- Python 3
- JSON
- pathlib
- File Handling
- pytest
- Modular Programming
- Localization

---

## Project Structure / Proje Yapısı

```text
personal-notes-manager/
│
├── config.py
├── localization.py
├── main.py
├── README.md
├── .gitignore
│
├── data/
│   ├── tasks.txt
│   ├── shopping.txt
│   └── reminders.txt
│
├── managers/
│   ├── __init__.py
│   ├── collection_manager.py
│   ├── task_manager.py
│   ├── shopping_manager.py
│   └── reminder_manager.py
│
├── utils/
│   ├── __init__.py
│   ├── file_handler.py
│   └── input_handler.py
│
└── tests/
    ├── __init__.py
    ├── test_collection_manager.py
    ├── test_file_handler.py
    ├── test_input_handler.py
    ├── test_main.py
    ├── test_reminder_manager.py
    ├── test_shopping_manager.py
    └── test_task_manager.py
```

---

## Installation / Kurulum

### 1. Clone the repository / Depoyu klonlayın

```bash
git clone https://github.com/alicantts/personal-notes-manager.git
```

### 2. Navigate to the project directory / Proje klasörüne gidin

```bash
cd personal-notes-manager
```

### 3. Run the application / Uygulamayı çalıştırın

```bash
python main.py
```

### 4. Select a language / Dil seçin

When the application starts, select your preferred language:

- `1` - Türkçe
- `2` - English

Uygulama başladığında kullanmak istediğiniz dili seçin:

- `1` - Türkçe
- `2` - English

---

## Running Tests / Testleri Çalıştırma

This project uses `pytest` for automated testing.

Bu proje otomatik testler için `pytest` kullanır.

### 1. Install pytest / pytest'i yükleyin

```bash
python -m pip install pytest
```

### 2. Run the test suite / Testleri çalıştırın

```bash
python -m pytest -v
```

---

## Data Storage / Veri Saklama

The application stores data locally in the `data/` directory.

Uygulama verileri yerel olarak `data/` klasöründe saklanır.

- Tasks are stored in `tasks.txt` using JSON.
- Shopping items are stored in `shopping.txt` using JSON.
- Reminders are stored in `reminders.txt` as plain text.

- Görevler JSON formatında `tasks.txt` dosyasında saklanır.
- Alışveriş ürünleri JSON formatında `shopping.txt` dosyasında saklanır.
- Hatırlatmalar düz metin olarak `reminders.txt` dosyasında saklanır.

The `data/` directory is excluded from Git to keep personal data out of the repository.

Kişisel verilerin Git deposuna eklenmesini önlemek için `data/` klasörü Git dışında tutulur.

---

## Future Improvements / Gelecekteki Geliştirmeler

- Add reminder editing functionality.
- Improve the command-line user interface.
- Add more advanced data validation.
- Expand automated test coverage.

- Hatırlatma düzenleme özelliği eklemek.
- Komut satırı arayüzünü geliştirmek.
- Daha gelişmiş veri doğrulama mekanizmaları eklemek.
- Otomatik test kapsamını genişletmek.

---

## License / Lisans

No license has been specified for this project yet.

Bu proje için henüz bir lisans belirtilmemiştir.
