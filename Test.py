import os
import zipfile
import shutil

def extract_zip():
    """
    سؤال المستخدم عن اسم الملف المضغوط وفك الضغط
    """
    # سؤال المستخدم عن اسم الملف
    zip_filename = input("أدخل اسم الملف المضغوط (مثال: exemple.zip): ").strip()
    
    # التحقق من وجود الملف
    if not os.path.exists(zip_filename):
        print(f"❌ خطأ: الملف '{zip_filename}' غير موجود!")
        return
    
    # التحقق من أن الملف هو ملف ZIP
    if not zipfile.is_zipfile(zip_filename):
        print(f"❌ خطأ: '{zip_filename}' ليس ملف ZIP صحيح!")
        return
    
    # استخراج اسم المجلد من اسم الملف (بدون الامتداد .zip)
    folder_name = os.path.splitext(zip_filename)[0]
    
    # التحقق من وجود المجلد بالفعل
    if os.path.exists(folder_name):
        print(f"⚠️  المجلد '{folder_name}' موجود بالفعل!")
        choice = input("هل تريد حذفه وإنشاء مجلد جديد؟ (نعم/لا): ").strip().lower()
        if choice in ['نعم', 'yes', 'y']:
            shutil.rmtree(folder_name)
            print(f"✅ تم حذف المجلد القديم")
        else:
            print("❌ تم الإلغاء")
            return
    
    # إنشاء المجلد
    os.makedirs(folder_name, exist_ok=True)
    print(f"📁 تم إنشاء المجلد: {folder_name}")
    
    # فك ضغط داخل المجلد
    try:
        with zipfile.ZipFile(zip_filename, 'r') as zip_ref:
            zip_ref.extractall(folder_name)
        print(f"✅ تم فك الضغط بنجاح داخل المجلد '{folder_name}'")
    except Exception as e:
        print(f"❌ خطأ أثناء فك الضغط: {e}")
        return
    
    # عرض الملفات المستخرجة
    print(f"\n📋 الملفات المستخرجة:")
    for item in os.listdir(folder_name):
        item_path = os.path.join(folder_name, item)
        if os.path.isdir(item_path):
            print(f"   📁 {item}/")
        else:
            print(f"   📄 {item}")

if __name__ == "__main__":
    extract_zip()
