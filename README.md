# 📝 Personal Notes Manager

**A simple, bilingual personal management application for organizing your daily tasks, shopping lists, and reminders.**

**Günlük görevlerinizi, alışveriş listelerinizi ve kişisel hatırlatmalarınızı kolayca yönetmenizi sağlayan, iki dilli kişisel yönetim uygulaması.**

---

## 🚀 Getting Started / Başlarken

### No Python or Git Installation Required!

You do not need to install Python or Git to use the application if you download a ready-to-run version from the Releases section.

Simply download the appropriate version for your operating system, extract the files if necessary, and launch the application.

**You can use the application without any programming knowledge.**

### Python veya Git Kurulumu Gerekmiyor!

Uygulamanın hazır çalıştırılabilir sürümünü indirmeniz durumunda bilgisayarınıza Python veya Git kurmanıza gerek yoktur.

İşletim sisteminize uygun sürümü indirin, gerekiyorsa dosyaları çıkartın ve uygulamayı başlatın.

**Uygulamayı kullanmak için herhangi bir programlama bilgisine ihtiyacınız yoktur.**

> Note: Ready-to-run packages for Windows, Linux and macOS will be published in the Releases section. Until these packages are available, running the source code requires Python.

---

## ✨ Features / Özellikler

- **Task Management / Görev Yönetimi**
  - Add new tasks.
  - View existing tasks.
  - Mark tasks as completed.
  - Delete individual tasks.
  - Clear completed tasks.

- **Shopping List Management / Alışveriş Listesi Yönetimi**
  - Add shopping items.
  - View shopping lists.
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
  - JSON-based task and shopping data.
  - Text-based reminder storage.

- **Data Protection / Veri Koruması**
  - Automatic data directory initialization.
  - Duplicate entry prevention.
  - Backup creation when invalid JSON data is detected.
  - Input validation and error handling.

---

## 💻 Supported Operating Systems / Desteklenen İşletim Sistemleri

| Operating System | Support |
|---|---|
| Windows 10 / 11 | Supported* |
| Linux (Ubuntu, Linux Mint, Debian) | Supported* |
| macOS | Supported* |

*Source-code execution requires a compatible Python installation. Ready-to-run packages will be provided separately for each operating system.*

---

## 📦 Download / İndirme

You can download the project in two different ways.

### Option 1: Ready-to-Run Application

Recommended for users who simply want to use the application.

Visit the Releases page:

https://github.com/alicantts/personal-notes-manager/releases

1. Select the latest release.
2. Download the package for your operating system.
3. Extract the downloaded archive if necessary.
4. Launch the application.

No Git or Python installation is required when using a compatible packaged version.

### Option 2: Download Source Code

You can download the source code directly from GitHub without installing Git.

1. Visit the repository:
   https://github.com/alicantts/personal-notes-manager
2. Click the **Code** button.
3. Select **Download ZIP**.
4. Extract the downloaded archive.

Python is required to run the source code.

---

## 🛠️ Requirements / Gereksinimler

For running the source code:

| Software | Requirement | Purpose |
|---|---|---|
| Python 3 | Required | Running the application |
| Git | Optional | Cloning the repository |
| pytest | Optional | Running automated tests |

The application uses Python standard libraries for its core functionality. No additional third-party packages are required to run the application.

---

## 🐍 Python Installation / Python Kurulumu

Download Python from the official website:

https://www.python.org/downloads/

### Check Python Version / Python Sürümünü Kontrol Etme

**Windows (PowerShell / CMD):**

```powershell
py --version
```

Alternatively:

```powershell
python --version
```

**Linux / macOS (Terminal):**

```bash
python3 --version
```

If Python is installed correctly, the installed version will be displayed.

---

## 🔧 Git Installation / Git Kurulumu

Git is optional and is only needed if you want to clone the repository or contribute to development.

Download Git:

https://git-scm.com/downloads

### Check Git Version / Git Sürümünü Kontrol Etme

Run the following command on Windows, Linux or macOS:

```bash
git --version
```

If Git is installed correctly, its version will be displayed.

---

## ⚙️ Installation and Usage / Kurulum ve Kullanım

### 🪟 Windows

Open PowerShell or Command Prompt.

**1. Clone the repository:**

```powershell
git clone https://github.com/alicantts/personal-notes-manager.git
```

**2. Navigate to the project directory:**

```powershell
cd personal-notes-manager
```

**3. Create a virtual environment:**

```powershell
py -m venv .venv
```

**4. Activate the virtual environment:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**5. Run the application:**

```powershell
py main.py
```

### 🐧 Linux

Open your terminal.

**1. Install Python and Git (Ubuntu / Linux Mint / Debian):**

```bash
sudo apt update
sudo apt install python3 python3-venv git
```

**2. Clone the repository:**

```bash
git clone https://github.com/alicantts/personal-notes-manager.git
```

**3. Navigate to the project directory:**

```bash
cd personal-notes-manager
```

**4. Create a virtual environment:**

```bash
python3 -m venv .venv
```

**5. Activate the virtual environment:**

```bash
source .venv/bin/activate
```

**6. Run the application:**

```bash
python3 main.py
```

### 🍎 macOS

Open Terminal.

**1. Install Git:**

```bash
xcode-select --install
```

**2. Install Python:**

Download the macOS installer:

https://www.python.org/downloads/macos/

**3. Verify installations:**

```bash
git --version
python3 --version
```

**4. Clone the repository:**

```bash
git clone https://github.com/alicantts/personal-notes-manager.git
```

**5. Navigate to the project directory:**

```bash
cd personal-notes-manager
```

**6. Create a virtual environment:**

```bash
python3 -m venv .venv
```

**7. Activate the virtual environment:**

```bash
source .venv/bin/activate
```

**8. Run the application:**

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

Note: The `data/` directory and its files are created automatically when needed.

Not: `data/` klasörü ve gerekli dosyalar ihtiyaç duyulduğunda otomatik oluşturulur.

---

## 💾 Data Storage / Veri Saklama

All application data is stored locally on your computer.

- `tasks.txt`: Stores task information in JSON format.
- `shopping.txt`: Stores shopping list information in JSON format.
- `reminders.txt`: Stores reminders as plain text.

Your personal data is not uploaded to a remote server.

All data remains on your local device.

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