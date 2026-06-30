import os
import json
from datetime import datetime, timedelta


class LibrarySystem:
    def __init__(self, filename="library_data.json"):
        self.filename = filename
        self.load_data()

    def load_data(self):
        """Fayldan kitoblar bazasini yuklash yoki yangi yaratish"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    self.data = json.load(f)
            except json.JSONDecodeError:
                print("⚠ Fayl shikastlangan! Yangi baza yaratilmoqda...")
                self.data = {"kitoblar": [], "ijaralar": []}
        else:
            self.data = {"kitoblar": [], "ijaralar": []}

    def save_data(self):
        """Ma'lumotlarni saqlash"""
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=4)

    def add_book(self, title, author, isbn):
        """Yangi kitob qo'shish"""
        for book in self.data["kitoblar"]:
            if book["isbn"] == isbn:
                print(f"❌ {isbn} raqamli kitob allaqachon mavjud!")
                return

        self.data["kitoblar"].append({
            "title": title,
            "author": author,
            "isbn": isbn,
            "status": "kutubxonada"
        })
        self.save_data()
        print(f"📚 '{title}' kitobi bazaga qo'shildi!")

    def borrow_book(self, isbn, student_name):
        """Kitobni ijaraga berish"""
        for book in self.data["kitoblar"]:
            if book["isbn"] == isbn:
                if book["status"] == "ijarada":
                    print("❌ Kechirasiz, bu kitob hozir ijaraga berilgan!")
                    return

                book["status"] = "ijarada"
                return_date = (datetime.now() + timedelta(days=14)).strftime("%Y-%m-%d")

                self.data["ijaralar"].append({
                    "isbn": isbn,
                    "student": student_name,
                    "borrow_date": datetime.now().strftime("%Y-%m-%d"),
                    "return_date": return_date
                })
                self.save_data()
                print(f"📖 Kitob {student_name}ga berildi. Qaytarish muddati: {return_date}")
                return
        print("❌ Bunday kitob topilmadi!")

    def return_book(self, isbn):
        """Kitobni qaytarib topshirish"""
        for book in self.data["kitoblar"]:
            if book["isbn"] == isbn:
                if book["status"] == "kutubxonada":
                    print("⚠ Bu kitob allaqachon kutubxonada turibdi!")
                    return

                book["status"] = "kutubxonada"
                self.data["ijaralar"] = [i for i in self.data["ijaralar"] if i["isbn"] != isbn]
                self.save_data()
                print("✅ Kitob muvaffaqiyatli qaytarildi!")
                return
        print("❌ Noto'g'ri ISBN!")

    def search_books(self, query):
        """Kitoblarni nomi yoki muallifi bo'yicha qidirish"""
        results = [b for b in self.data["kitoblar"] if
                   query.lower() in b["title"].lower() or query.lower() in b["author"].lower()]

        if not results:
            print("🔍 Hech narsa topilmadi.")
            return

        print(f"\n🔍 Qidiruv natijalari ({len(results)} ta):")
        print("-" * 50)
        for b in results:
            print(f"📌 {b['title']} - {b['author']} [ISBN: {b['isbn']}] ({b['status']})")
        print("-" * 50)


def main():
    lib = LibrarySystem()

    # Test uchun boshlang'ich ma'lumotlar (agar baza bo'sh bo'lsa)
    if not lib.data["kitoblar"]:
        lib.add_book("O'tkan Kunlar", "Abdulla Qodiriy", "1111")
        lib.add_book("Yulduzli Tunlar", "Pirimqul Qodirov", "2222")
        lib.add_book("Dunyoning Ishlari", "O'tkir Hoshimov", "3333")

    while True:
        print("\n--- KUTUBXONA TIZIMI ---")
        print("1. Kitob qo'shish")
        print("2. Kitobni ijaraga berish")
        print("3. Kitobni qaytarib olish")
        print("4. Kitob qidirish")
        print("5. Chiqish")

        choice = input("Tanlang (1-5): ")

        if choice == "1":
            t = input("Kitob nomi: ")
            a = input("Muallif: ")
            i = input("ISBN kodi: ")
            lib.add_book(t, a, i)
        elif choice == "2":
            i = input("Kitob ISBN kodi: ")
            s = input("Talaba ismi: ")
            lib.borrow_book(i, s)
        elif choice == "3":
            i = input("Qaytarilayotgan kitob ISBN kodi: ")
            lib.return_book(i)
        elif choice == "4":
            q = input("Qidiruv matni (Nomi yoki Muallifi): ")
            lib.search_books(q)
        elif choice == "5":
            print("👋 Tizim to'xtatildi.")
            break
        else:
            print("❌ Noto'g'ri buyruq!")


if __name__ == "__main__":
    main()