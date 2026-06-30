import os
import json
import datetime
import pandas as pd
import matplotlib.pyplot as plt


class EduTracker:
    def __init__(self, filename="education_data.json"):
        self.filename = filename
        self.subjects = ["Dasturlash (Python)", "Ma'lumotlar Bazasi", "Matematika", "Ingliz tili", "Algoritmlar"]
        self.load_data()

    def load_data(self):
        """Ma'lumotlarni fayldan yuklash yoki yangi JSON tuzilma yaratish"""
        if os.path.exists(self.filename):
            with open(self.filename, 'r', encoding='utf-8') as f:
                self.data = json.load(f)
        else:
            self.data = {"baholar": [], "o_qish_vaqti": []}

    def save_data(self):
        """Ma'lumotlarni JSON faylga yozish"""
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=4)

    def add_grade(self, subject, grade):
        """Fan bo'yicha olingan bahoni (foizni: 0-100) qo'shish"""
        if subject not in self.subjects:
            print("❌ Noto'g'ri fan kiritildi!")
            return

        try:
            grade_val = float(grade)
            if not (0 <= grade_val <= 100):
                print("❌ Baho 0 va 100 oralig'ida bo'lishi kerak!")
                return
        except ValueError:
            print("❌ Iltimos, raqam kiriting!")
            return

        date_str = datetime.date.today().strftime("%Y-%m-%d")
        self.data["baholar"].append({
            "fan": subject,
            "baho": grade_val,
            "sana": date_str
        })
        self.save_data()
        print(f"🎯 '{subject}' fanidan {grade_val}% muvaffaqiyatli saqlandi!")

    def add_study_time(self, subject, minutes):
        """Fanga sarflangan vaqtni (daqiqa) yozish"""
        if subject not in self.subjects:
            print("❌ Noto'g'ri fan kiritildi!")
            return

        try:
            mins = int(minutes)
            if mins <= 0:
                print("❌ Vaqt noldan katta bo'lishi kerak!")
                return
        except ValueError:
            print("❌ Iltimos, butun raqam kiriting!")
            return

        date_str = datetime.date.today().strftime("%Y-%m-%d")
        self.data["o_qish_vaqti"].append({
            "fan": subject,
            "daqiqa": mins,
            "sana": date_str
        })
        self.save_data()
        print(f"⏱ '{subject}' uchun {mins} daqiqa dars qilish vaqti yozildi!")

    def get_academic_summary(self):
        """Umumiy ta'lim ko'rsatkichlari hisoboti"""
        print("\n" + "=" * 45)
        print(f"📊 AKADEMIK ERISHILGAN NATIJALAR")
        print("=" * 45)

        if not self.data["baholar"]:
            print("Hozircha baholar kiritilmagan.")
        else:
            df_g = pd.DataFrame(self.data["baholar"])
            avg_grades = df_g.groupby("fan")["baho"].mean()
            print("📚 Fanlar bo'yicha o'rtacha o'zlashtirish:")
            for sub, avg in avg_grades.items():
                print(f" - {sub}: {avg:.1f}%")

            total_avg = df_g["baho"].mean()
            print(f"\n⭐ Umumiy O'rtacha GPA / Reyting: {total_avg:.1f}%")

        if self.data["o_qish_vaqti"]:
            df_t = pd.DataFrame(self.data["o_qish_vaqti"])
            total_time = df_t["daqiqa"].sum()
            print(f"⏱ Jami dars qilingan vaqt: {total_time // 60} soat {total_time % 60} daqiqa")
        print("=" * 45)

    def show_analytics(self):
        """Matplotlib orqali o'quv tahlili grafiklarini chizish"""
        if not self.data["baholar"] and not self.data["o_qish_vaqti"]:
            print("⚠ Grafik chizish uchun ma'lumotlar yetarli emas!")
            return

        plt.figure(figsize=(12, 5))

        # 1-Grafik: Fanlar bo'yicha o'rtacha o'zlashtirish (Bar Chart)
        plt.subplot(1, 2, 1)
        if self.data["baholar"]:
            df_g = pd.DataFrame(self.data["baholar"])
            avg_grades = df_g.groupby("fan")["baho"].mean()
            avg_grades.plot(kind='bar', color='#9b59b6', alpha=0.8)
            plt.title("Fanlar bo'yicha o'rtacha baholar (%)")
            plt.ylabel("Foiz (%)")
            plt.ylim(0, 110)
            plt.xticks(rotation=30, ha='right')
            plt.grid(axis='y', linestyle='--', alpha=0.5)

        # 2-Grafik: Qaysi fanga qancha vaqt sarflandi (Pie Chart)
        plt.subplot(1, 2, 2)
        if self.data["o_qish_vaqti"]:
            df_t = pd.DataFrame(self.data["o_qish_vaqti"])
            time_per_sub = df_t.groupby("fan")["daqiqa"].sum()
            plt.pie(time_per_sub, labels=time_per_sub.index, autopct='%1.1f%%', startangle=140,
                    colors=['#3498db', '#2ecc71', '#e74c3c', '#f1c40f', '#e67e22'])
            plt.title("O'qishga sarflangan vaqt ulushi")

        plt.tight_layout()
        print("🎨 Grafik tahlil tayyorlanmoqda... Oynaga qarang.")
        plt.show()

    def load_demo_data(self):
        """Dasturni tekshirish uchun sun'iy ta'lim ma'lumotlarini yuklash"""
        today = datetime.date.today()
        self.data["baholar"] = [
            {"fan": "Dasturlash (Python)", "baho": 75,
             "sana": (today - datetime.timedelta(days=4)).strftime("%Y-%m-%d")},
            {"fan": "Dasturlash (Python)", "baho": 90,
             "sana": (today - datetime.timedelta(days=2)).strftime("%Y-%m-%d")},
            {"fan": "Matematika", "baho": 60, "sana": (today - datetime.timedelta(days=3)).strftime("%Y-%m-%d")},
            {"fan": "Matematika", "baho": 85, "sana": (today - datetime.timedelta(days=1)).strftime("%Y-%m-%d")},
            {"fan": "Ma'lumotlar Bazasi", "baho": 80,
             "sana": (today - datetime.timedelta(days=2)).strftime("%Y-%m-%d")},
            {"fan": "Ingliz tili", "baho": 95, "sana": today.strftime("%Y-%m-%d")},
            {"fan": "Algoritmlar", "baho": 70, "sana": today.strftime("%Y-%m-%d")}
        ]
        self.data["o_qish_vaqti"] = [
            {"fan": "Dasturlash (Python)", "daqiqa": 120,
             "sana": (today - datetime.timedelta(days=4)).strftime("%Y-%m-%d")},
            {"fan": "Matematika", "daqiqa": 90, "sana": (today - datetime.timedelta(days=3)).strftime("%Y-%m-%d")},
            {"fan": "Dasturlash (Python)", "daqiqa": 150,
             "sana": (today - datetime.timedelta(days=2)).strftime("%Y-%m-%d")},
            {"fan": "Ma'lumotlar Bazasi", "daqiqa": 80,
             "sana": (today - datetime.timedelta(days=2)).strftime("%Y-%m-%d")},
            {"fan": "Matematika", "daqiqa": 60, "sana": (today - datetime.timedelta(days=1)).strftime("%Y-%m-%d")},
            {"fan": "Ingliz tili", "daqiqa": 45, "sana": today.strftime("%Y-%m-%d")},
            {"fan": "Algoritmlar", "daqiqa": 100, "sana": today.strftime("%Y-%m-%d")}
        ]
        self.save_data()
        print("✅ Akademik test ma'lumotlari muvaffaqiyatli yuklandi!")


def main():
    tracker = EduProgress()

    while True:
        print("\n--- 📚 EDUPROGRESS: AKADEMIK REYTING TRACKER ---")
        print("1. Yangi olingan baho/foizni kiritish")
        print("2. Dars qilingan vaqtni yozish")
        print("3. Umumiy akademik hisobotni ko'rish")
        print("4. O'zlashtirish grafiklarini ochish (Matplotlib)")
        print("5. Demo ma'lumotlarni yuklash (Tavsiya etiladi)")
        print("6. Chiqish")

        choice = input("Tanlang (1-6): ").strip()

        if choice == "1":
            print("Fanlar:", ", ".join(tracker.subjects))
            subject = input("Fanni aniq yozing: ")
            grade = input("Olingan natija (0-100% oralig'ida): ")
            tracker.add_grade(subject, grade)
        elif choice == "2":
            print("Fanlar:", ", ".join(tracker.subjects))
            subject = input("Fanni aniq yozing: ")
            minutes = input("Sarflangan vaqt (daqiqa hisobida): ")
            tracker.add_study_time(subject, minutes)
        elif choice == "3":
            tracker.get_academic_summary()
        elif choice == "4":
            tracker.show_analytics()
        elif choice == "5":
            tracker.load_demo_data()
        elif choice == "6":
            print("👋 Bilim olishdan to'xtamang! Dastur tugatildi.")
            break
        else:
            print("❌ Noto'g'ri buyruq! Qaytadan urinib ko'ring.")


if __name__ == "__main__":
    main()
