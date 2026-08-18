last_numbers = None

while True:
    print("\n==============================")
    print("   الحاسبة الإحصائية الشاملة")
    print("==============================")
    print("1. إدخال قائمة أرقام جديدة وتحليلها")
    print("2. عرض آخر نتيجة تحليل")
    print("3. خروج")

    choice = input("اختر رقمًا من 1 إلى 3: ")

    if choice == "1":
        last_numbers = get_numbers_from_user()
        display_statistics(last_numbers)

    elif choice == "2":
        if last_numbers is None:
            print("لا توجد نتيجة تحليل سابقة.")
        else:
            display_statistics(last_numbers)

    elif choice == "3":
        print("تم إنهاء البرنامج.")
        break

    else:
        print("خطأ: اختر رقمًا من 1 إلى 3.")