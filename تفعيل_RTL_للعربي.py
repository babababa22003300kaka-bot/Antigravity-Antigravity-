"""
🔄 سكريبت تفعيل RTL للعربي في Antigravity
============================================
شغّل السكريبت ده بعد أي Update عشان ترجع التعديل.
"""

import shutil
import os
import subprocess
import sys

def main():
    print("=" * 50)
    print("   🔄 تفعيل RTL للعربي في Antigravity")
    print("=" * 50)
    print()

    # المسارات
    script_dir = os.path.dirname(os.path.abspath(__file__))
    backup_file = os.path.join(script_dir, "cascade-panel_RTL_FIXED.html")
    
    local_appdata = os.environ.get("LOCALAPPDATA", "")
    target_file = os.path.join(
        local_appdata,
        "Programs", "Antigravity", "resources", "app",
        "extensions", "antigravity", "cascade-panel.html"
    )

    # التحقق من وجود النسخة الاحتياطية
    if not os.path.exists(backup_file):
        print(f"❌ مش لاقي ملف النسخة الاحتياطية:")
        print(f"   {backup_file}")
        print()
        print("💡 تأكد إن ملف cascade-panel_RTL_FIXED.html موجود في نفس المجلد")
        input("\nاضغط Enter للخروج...")
        return

    # التحقق من وجود مجلد Antigravity
    if not os.path.exists(os.path.dirname(target_file)):
        print("❌ مش لاقي مجلد Antigravity!")
        print("💡 تأكد إن البرنامج متنصب على الجهاز")
        input("\nاضغط Enter للخروج...")
        return

    # التحقق إن Antigravity مقفول
    try:
        result = subprocess.run(
            ["tasklist", "/FI", "IMAGENAME eq Antigravity.exe"],
            capture_output=True, text=True
        )
        if "Antigravity.exe" in result.stdout:
            print("⚠️ Antigravity لسه شغال!")
            print()
            choice = input("عايز أقفله تلقائياً؟ (y/n): ").strip().lower()
            if choice == 'y':
                subprocess.run(["taskkill", "/F", "/IM", "Antigravity.exe"], 
                             capture_output=True)
                print("✅ تم قفل Antigravity")
                print()
            else:
                print("❌ اقفل Antigravity الأول وبعدين شغلني تاني")
                input("\nاضغط Enter للخروج...")
                return
    except Exception:
        pass

    # نسخ الملف
    try:
        shutil.copy2(backup_file, target_file)
        print("✅ تم بنجاح! 🎉")
        print()
        print("دلوقتي افتح Antigravity وهتلاقي العربي مظبوط RTL! ✨")
    except PermissionError:
        print("❌ مفيش صلاحية! جرب تشغل السكريبت كـ Administrator")
    except Exception as e:
        print(f"❌ في مشكلة: {e}")

    print()
    input("اضغط Enter للخروج...")

if __name__ == "__main__":
    main()
