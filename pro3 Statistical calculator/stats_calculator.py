#       **  حاسبة إحصائية شاملة  ** 
# بالمساعدة مع جوجل كولاب تم حل هذا النموذج ******************************
# المعادلات التي استخدمتها:
# المتوسط = مجموع القيم / عدد القيم
# التباين = مجموع (القيمة - المتوسط)^2 / عدد القيم
# الانحراف المعياري = الجذر التربيعي للتباين
# المدى = أكبر قيمة - أصغر قيمة
# IQR = Q3 - Q1
# Outlier إذا كانت القيمة أقل من Q1 - 1.5*IQR
# أو أكبر من Q3 + 1.5*IQR
# المعادلة التي استصعبتها:
# أكثر جزء احتاج مني تركيزًا كان حساب Q1 وQ3 واستخدام IQR لاكتشاف القيم الشاذة.
# حيث يتم حساب IQR من خلال طرح Q1 من Q3، ثم تحديد الحد الأدنى والحد الأعلى
# باستخدام 1.5 × IQR، وبعدها يتم اعتبار أي قيمة خارج هذين الحدين قيمة شاذة.


def calculate_count(numbers):
    return len(numbers)


def calculate_sum(numbers):
    total = 0

    for number in numbers:
        total += number

    return total


def calculate_mean(numbers):
    return calculate_sum(numbers) / calculate_count(numbers)


def calculate_median(numbers):
    sorted_numbers = sorted(numbers)
    count = len(sorted_numbers)

    middle = count // 2

    if count % 2 == 1:
        return sorted_numbers[middle]
    else:
        return (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2


def calculate_mode(numbers):
    frequencies = {}

    for number in numbers:
        if number in frequencies:
            frequencies[number] += 1
        else:
            frequencies[number] = 1

    highest_frequency = max(frequencies.values())

    modes = []

    for number, frequency in frequencies.items():
        if frequency == highest_frequency:
            modes.append(number)

    # إذا كل القيم تكررت مرة واحدة
    if highest_frequency == 1:
        return []

    return modes


def calculate_variance(numbers):
    mean = calculate_mean(numbers)

    total = 0

    for number in numbers:
        total += (number - mean) ** 2

    return total / len(numbers)


def calculate_std(numbers):
    variance = calculate_variance(numbers)

    return variance ** 0.5


def find_min_max(numbers):
    minimum = numbers[0]
    maximum = numbers[0]

    for number in numbers:
        if number < minimum:
            minimum = number

        if number > maximum:
            maximum = number

    return minimum, maximum


def calculate_range(numbers):
    minimum, maximum = find_min_max(numbers)

    return maximum - minimum

#ex:
numbers = [12, 45, 23, 67, 34, 23, 89]

print("Count:", calculate_count(numbers))
print("Sum:", calculate_sum(numbers))
print("Mean:", calculate_mean(numbers))
print("Median:", calculate_median(numbers))
print("Mode:", calculate_mode(numbers))
print("Variance:", calculate_variance(numbers))
print("Standard Deviation:", calculate_std(numbers))
print("Min and Max:", find_min_max(numbers))
print("Range:", calculate_range(numbers))

##___________________________________________________________________________________
def calculate_quartiles(numbers):
    sorted_numbers = sorted(numbers)
    count = len(sorted_numbers)

    # Q2 = الوسيط
    q2 = calculate_median(sorted_numbers)

    # إذا عدد القيم 1 فقط
    if count == 1:
        return sorted_numbers[0], sorted_numbers[0], sorted_numbers[0]

    # النصف الأول
    if count % 2 == 0:
        lower_half = sorted_numbers[:count // 2]
        upper_half = sorted_numbers[count // 2:]
    else:
        lower_half = sorted_numbers[:count // 2]
        upper_half = sorted_numbers[count // 2 + 1:]

    q1 = calculate_median(lower_half)
    q3 = calculate_median(upper_half)

    return q1, q2, q3


def detect_outliers_iqr(numbers):
    q1, q2, q3 = calculate_quartiles(numbers)

    iqr = q3 - q1

    lower_limit = q1 - (1.5 * iqr)
    upper_limit = q3 + (1.5 * iqr)

    outliers = []

    for number in numbers:
        if number < lower_limit or number > upper_limit:
            outliers.append(number)

    return outliers

#ex:
q1, q2, q3 = calculate_quartiles(numbers)

print("Q1:", q1)
print("Q2:", q2)
print("Q3:", q3)

print("Outliers:", detect_outliers_iqr(numbers))

#ex:
numbers = [100, 110, 120, 130, 140, 150, 5000]

print("Outliers:", detect_outliers_iqr(numbers))

##___________________________________________________________________________________

def get_numbers_from_user():
    while True:
        user_input = input("ادخل الأرقام مفصولة بفاصلة: ")

        # التأكد أن المستخدم لم يترك الإدخال فارغًا
        if user_input.strip() == "":
            print("خطأ: لازم تدخل رقم واحد على الأقل.")
            continue

        try:
            parts = user_input.split(",")

            numbers = []

            for part in parts:
                number = float(part.strip())
                numbers.append(number)

            if len(numbers) == 0:
                print("خطأ: لازم تدخل رقم واحد على الأقل.")
                continue

            return numbers

        except ValueError:
            print("خطأ: تأكد أنك أدخلت أرقام فقط، مثل: 12, 45, 23")

#ex:
numbers = get_numbers_from_user()
print("الأرقام التي أدخلتها:", numbers)

##______________________________________________________________________________________
def display_statistics(numbers):
    print("\n=== نتائج التحليل الإحصائي ===")

    print("عدد القيم:", calculate_count(numbers))
    print("المجموع:", calculate_sum(numbers))

    mean = calculate_mean(numbers)
    print("المتوسط:", round(mean, 2))

    print("الوسيط:", calculate_median(numbers))

    modes = calculate_mode(numbers)

    if modes:
        print("المنوال:", modes)
    else:
        print("المنوال: لا يوجد")

    print("التباين:", round(calculate_variance(numbers), 2))
    print("الانحراف المعياري:", round(calculate_std(numbers), 2))

    minimum, maximum = find_min_max(numbers)

    print("أصغر قيمة:", minimum)
    print("أكبر قيمة:", maximum)
    print("المدى:", calculate_range(numbers))

    q1, q2, q3 = calculate_quartiles(numbers)

    print("الربع الأول (Q1):", q1)
    print("الوسيط (Q2):", q2)
    print("الربع الثالث (Q3):", q3)

    outliers = detect_outliers_iqr(numbers)

    if outliers:
        print("القيم الشاذة (Outliers):", outliers)
    else:
        print("القيم الشاذة (Outliers): لا توجد")

#ex :
numbers = [12, 45, 23, 67, 34, 23, 89]

display_statistics(numbers)

##___________________________________________________________________________________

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
        print("تم إنهاء البرنامج. شكرًا لاستخدام الحاسبة.")
        break

    else:
        print("خطأ: اختر رقمًا من 1 إلى 3.")

#ex: 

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

        #رح نعمله كتجارب في صفحة ثانية " "

##_____________________________________________________________________________________
