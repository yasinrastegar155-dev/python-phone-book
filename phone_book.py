phone_book = {
    "sara": ["09011111111"]
}

menu_text = """
--- دفترچه تلفن ---
1- افزودن مخاطب
2- افزودن شماره به مخاطب
3- جستجوی شماره تلفن با اسم
4- حذف مخاطب
5- تعداد مخاطبین
6- خروج
"""

while True:

    user_choice = input(menu_text)

    if user_choice == "6" or user_choice == "":
        print("خداحافظ")
        break

    result_message = ""

    # افزودن مخاطب
    if user_choice == "1":
        name = input("نام مخاطب: ")

        if name in phone_book:
            result_message = "این مخاطب از قبل وجود دارد"
        else:
            number = input("شماره تلفن: ")
            phone_book[name] = [number]
            result_message = "مخاطب با موفقیت اضافه شد"

    # افزودن شماره به مخاطب
    elif user_choice == "2":
        name = input("نام مخاطب: ")

        if name not in phone_book:
            result_message = "مخاطب پیدا نشد"
        else:
            number = input("شماره جدید: ")
            phone_book[name].append(number)
            result_message = "شماره جدید اضافه شد"

    # جستجوی مخاطب
    elif user_choice == "3":
        name = input("نام مخاطب: ")

        if name in phone_book:
            result_message = str(phone_book[name])
        else:
            result_message = "مخاطب پیدا نشد"

    # حذف مخاطب
    elif user_choice == "4":
        name = input("نام مخاطب: ")

        if name in phone_book:
            del phone_book[name]
            result_message = "مخاطب حذف شد"
        else:
            result_message = "مخاطب پیدا نشد"

    # تعداد مخاطبین
    elif user_choice == "5":
        result_message = "تعداد مخاطبین: " + str(len(phone_book))

    # ورودی نامعتبر
    else:
        result_message = "ورودی باید مقداری بین 1 تا 6 باشد"

    result_message += "\nآیا می‌خواهی ادامه بدی؟ (بله/خیر) "

    cont = input(result_message)

    if cont == "خیر" or cont == "":
        print("خداحافظ")
        break
