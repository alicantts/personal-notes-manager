TRANSLATIONS = {
    "tr": {
        # Main menus
        "main_menu": "ANA MENÜ",
        "task_menu": "GÖREV MENÜSÜ",
        "shopping_menu": "ALIŞVERİŞ MENÜSÜ",
        "reminder_menu": "HATIRLATMA MENÜSÜ",
        "tasks": "Görevler",
        "shopping": "Alışveriş",
        "reminders": "Hatırlatmalar",
        "exit": "Çıkış",
        "back": "Geri dön",
        # Task menu
        "show_tasks": "Görevleri göster",
        "add_task": "Görev ekle",
        "toggle_task": "Görev durumunu değiştir",
        "delete_task": "Görev sil",
        "clear_completed_tasks": "Tamamlanan görevleri temizle",
        # Shopping menu
        "show_shopping_items": "Alışveriş listesini göster",
        "add_shopping_item": "Ürün ekle",
        "toggle_shopping_item": "Ürün durumunu değiştir",
        "delete_shopping_item": "Ürün sil",
        "clear_purchased_items": "Alınan ürünleri temizle",
        # Reminder menu
        "show_reminders": "Hatırlatmaları göster",
        "add_reminder": "Hatırlatma ekle",
        "delete_reminder": "Hatırlatma sil",
        # General messages
        "invalid_option": "Geçersiz seçenek. Lütfen tekrar deneyin.",
        "thank_you": "Not Defteri'ni kullandığınız için teşekkürler.",
        # Collection manager messages
        "task_label": "görev",
        "shopping_item_label": "alışveriş ürünü",
        "pending": "bekliyor",
        "completed": "tamamlandı",
        "to_buy": "alınacak",
        "purchased": "alındı",
        "no_items_found": "Hiç {item_label} bulunamadı.",
        "enter_new_item": "Yeni {item_label} girin: ",
        "item_cannot_be_empty": "Öğe boş bırakılamaz.",
        "item_already_exists": "Bu öğe zaten mevcut.",
        "item_added_successfully": "Öğe başarıyla eklendi.",
        "item_status_updated": "{item_label} durumu güncellendi.",
        "item_deleted_successfully": "{item_label} başarıyla silindi.",
        "no_completed_items_found": "Tamamlanmış {item_label} bulunamadı.",
        "completed_items_deleted": "{count} tamamlanmış {item_label} silindi.",
        # Reminder manager messages
        "no_reminders_found": "Hiç hatırlatma bulunamadı.",
        "enter_new_reminder": "Yeni hatırlatma girin: ",
        "reminder_cannot_be_empty": "Hatırlatma boş bırakılamaz.",
        "reminder_added_successfully": "Hatırlatma başarıyla eklendi.",
        "reminder_deleted_successfully": "Hatırlatma '{reminder}' başarıyla silindi.",
        # Input handler messages
        "choose_option": "Bir seçenek seçin: ",
        "enter_item_number": "Öğe numarasını girin: ",
        "invalid_number": "Lütfen geçerli bir sayı girin.",
        "item_out_of_range": "Öğe numarası geçerli aralıkta değil.",
        "goodbye": "Uygulamadan güvenli şekilde çıkılıyor.",
    },
    "en": {
        # Main menus
        "main_menu": "MAIN MENU",
        "task_menu": "TASK MENU",
        "shopping_menu": "SHOPPING MENU",
        "reminder_menu": "REMINDER MENU",
        "tasks": "Tasks",
        "shopping": "Shopping",
        "reminders": "Reminders",
        "exit": "Exit",
        "back": "Back",
        # Task menu
        "show_tasks": "Show tasks",
        "add_task": "Add task",
        "toggle_task": "Change task status",
        "delete_task": "Delete task",
        "clear_completed_tasks": "Clear completed tasks",
        # Shopping menu
        "show_shopping_items": "Show shopping list",
        "add_shopping_item": "Add shopping item",
        "toggle_shopping_item": "Change shopping item status",
        "delete_shopping_item": "Delete shopping item",
        "clear_purchased_items": "Clear purchased items",
        # Reminder menu
        "show_reminders": "Show reminders",
        "add_reminder": "Add reminder",
        "delete_reminder": "Delete reminder",
        # General messages
        "invalid_option": "Invalid option. Please try again.",
        "thank_you": "Thank you for using Personal Notes Manager!",
        # Collection manager messages
        "task_label": "task",
        "shopping_item_label": "shopping item",
        "pending": "pending",
        "completed": "completed",
        "to_buy": "to_buy",
        "purchased": "purchased",
        "no_items_found": "No {item_label}s found.",
        "enter_new_item": "Enter a new {item_label}: ",
        "item_cannot_be_empty": "Item cannot be empty.",
        "item_already_exists": "This item already exists.",
        "item_added_successfully": "Item added successfully.",
        "item_status_updated": "{item_label} status updated.",
        "item_deleted_successfully": "{item_label} deleted successfully.",
        "no_completed_items_found": "No completed {item_label}s found.",
        "completed_items_deleted": "{count} completed {item_label}(s) deleted.",
        # Reminder manager messages
        "no_reminders_found": "No reminders found.",
        "enter_new_reminder": "Enter a new reminder: ",
        "reminder_cannot_be_empty": "Reminder cannot be empty.",
        "reminder_added_successfully": "Reminder added successfully.",
        "reminder_deleted_successfully": "Reminder '{reminder}' deleted successfully.",
        # Input handler messages
        "choose_option": "Choose an option: ",
        "enter_item_number": "Enter item number: ",
        "invalid_number": "Please enter a valid number.",
        "item_out_of_range": "Item number is out of range.",
        "goodbye": "Exiting the application safely.",
    },
}


_current_language = "en"


def set_language(language: str) -> None:
    """Set the application language."""

    global _current_language

    if language not in TRANSLATIONS:
        raise ValueError("Unsupported language.")

    _current_language = language


def translate(key: str) -> str:
    """Return the translation for the given key."""

    return TRANSLATIONS[_current_language].get(key, key)
