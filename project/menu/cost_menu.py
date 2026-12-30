def show_menu():
    print("Welcome to the Cost Menu")
    print("1.ثبت هزینه جدید")
    print("2.نمایش تمام هزینه‌ها")
    print("3.محاسبه مجموع هزینه‌ها")
    print("4.جست‌وجوی هزینه‌ها بر اساس تاریخ")
    print("5.دیدن هزینه دسته بندی های مختلف")
    print("6.جستوجوی هزینه ها بر اساس دسته بندی")
    print("7.خروج")
def get_menu():
    while True:
        menu=input("منو را وارد کنید:")
        if menu.isdigit():
            return int(menu)
        else:
            print("منو باید عدد باشد.")

