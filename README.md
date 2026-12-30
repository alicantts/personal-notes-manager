# 📝 Personal Notes Manager

**A simple, bilingual personal management application for organizing daily tasks, shopping lists, and reminders.**

**Günlük görevlerinizi, alışveriş listenizi ve hatırlatmalarınızı yönetmenizi sağlayan basit, iki dilli kişisel yönetim uygulaması.**

---

## ✨ Features / Özellikler

- **Task Management / Görev Yönetimi**
  - Add and view tasks.
  - Mark tasks as completed.
  - Delete individual tasks.
  - Clear completed tasks.

- **Shopping List Management / Alışveriş Listesi Yönetimi**
  - Add and view shopping items.
  - Mark items as purchased.
  - Delete individual items.
  - Clear purchased items.

- **Reminder Management / Hatırlatma Yönetimi**
  - Add personal reminders.
  - View saved reminders.
  - Delete reminders.

- **Bilingual Support / İki Dilli Kullanım**
  - Turkish and English language options.
  - Select your preferred language at startup.

- **Data Persistence / Veri Saklama**
  - Local data storage.
  - Data remains on your computer.
  - Automatic data directory initialization.

---

## 💻 Requirements / Gereksinimler

To run the application from source code, you need:

| Software | Requirement | Purpose |
|---|---|---|
| Python 3 | Required | Running the application |
| Git | Optional | Cloning the repository |
| pytest | Optional | Running automated tests |

The application uses Python standard libraries for its core functionality. No additional third-party packages are required to run the application.

**Python installation:**  
https://www.python.org/downloads/

**Git installation:**  
https://git-scm.com/downloads

---

## 🚀 Installation and Usage / Kurulum ve Kullanım

### 1. Download the Source Code / Kaynak Kodunu İndirme

You can download the project without installing Git.

1. Visit the repository:
   https://github.com/alicantts/personal-notes-manager
2. Click the **Code** button.
3. Select **Download ZIP**.
4. Extract the downloaded archive.

Alternatively, you can clone the repository using Git:

```bash
git clone https://github.com/alicantts/personal-notes-manager.git
```

### 2. Open the Project Directory / Proje Klasörünü Açma

```bash
cd personal-notes-manager
```

### 3. Create a Virtual Environment / Sanal Ortam Oluşturma

**Windows:**

```powershell
py -m venv .venv
```

**Linux / macOS:**

```bash
python3 -m venv .venv
```

### 4. Activate the Virtual Environment / Sanal Ortamı Etkinleştirme

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 5. Run the Application / Uygulamayı Çalıştırma

**Windows:**

```powershell
py main.py
```

**Linux / macOS:**

```bash
python3 main.py
```

---

## 🌍 Language Selection / Dil Seçimi

When the application starts, choose your preferred language:

| Option | Language |
|---|---|
| 1 | Türkçe |
| 2 | English |

Uygulama başladığında kullanmak istediğiniz dili seçebilirsiniz.

---

## 🧪 Running Tests / Testleri Çalıştırma

The project uses `pytest` for automated testing.

Install pytest:

**Windows:**

```powershell
py -m pip install pytest
```

**Linux / macOS:**

```bash
python3 -m pip install pytest
```

Run the tests:

**Windows:**

```powershell
py -m pytest -v
```

**Linux / macOS:**

```bash
python3 -m pytest -v
```

---

## 📁 Project Structure / Proje Yapısı

```text
personal-notes-manager/
│
├── main.py
├── config.py
├── localization.py
├── README.md
├── .gitignore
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
├── tests/
│   ├── __init__.py
│   ├── test_collection_manager.py
│   ├── test_file_handler.py
│   ├── test_input_handler.py
│   ├── test_main.py
│   ├── test_reminder_manager.py
│   ├── test_shopping_manager.py
│   └── test_task_manager.py
│
└── data/
    ├── tasks.txt
    ├── shopping.txt
    └── reminders.txt
```

The `data/` directory and its files are created automatically when needed.

`data/` klasörü ve gerekli dosyalar ihtiyaç duyulduğunda otomatik oluşturulur.

---

## 💾 Data Storage / Veri Saklama

All application data is stored locally on your computer.

| File | Description |
|---|---|
| `tasks.txt` | Stores task information in JSON format |
| `shopping.txt` | Stores shopping list information in JSON format |
| `reminders.txt` | Stores reminders as plain text |

Your personal data is not uploaded to a remote server.

Uygulama verileri bilgisayarınızda yerel olarak saklanır. Kişisel verileriniz uzak bir sunucuya yüklenmez.

---

## 🔒 Privacy / Gizlilik

- No user account required.
- No cloud account required.
- No remote database required.
- Local file-based storage.
- Your personal data stays on your device.

---

## 🛣️ Future Improvements / Gelecekteki Geliştirmeler

- [ ] Ready-to-run Windows application.
- [ ] Ready-to-run Linux application.
- [ ] Ready-to-run macOS application.
- [ ] Reminder editing functionality.
- [ ] Improved user interface.
- [ ] Advanced data validation.
- [ ] Expanded automated test coverage.

---

## 📜 License / Lisans

No license has been specified for this project yet.

Bu proje için henüz bir lisans belirtilmemiştir.

---

## 👨‍💻 Author / Geliştirici

**Alican Tutuş**

GitHub: https://github.com/alicantts

Project Repository:

https://github.com/alicantts/personal-notes-manager

---

⭐ If you find this project useful, consider giving it a star on GitHub!

⭐ Projeyi faydalı bulduysanız GitHub üzerinden yıldız vermeyi düşünebilirsiniz.