from project.models.category import Category
from project.models.cost import Cost
from project.system.time import Time
from project.system.in_csv import TomCsv


def add_cost(costs):
    while True:
        your_cost = input("هزینه خود را وارد کنید: ")
        if your_cost.isdigit() and int(your_cost)>0:
            your_cost = int(your_cost)
            break
        else:
            print("هزینه باید بصورت عددی باشد.")
    while True:
        category = input("دسته بندی:").strip()
        if category:
            break
        else:
            print("نمیتوانید دسته بندی را خالی بگذارید")

    time = Time.today()
    cost = Cost(your_cost, category, time)
    costs.append(cost)
    TomCsv.write_to_csv(cost.__dict__)
    print(f"{your_cost} در تاریخ {time} ثبت گردید.")


def show_costs():
    data = TomCsv.read_from_csv()
    if len(data) == 0:
        print("لیست خالی است.")
    else:
        sorted_cost = data.sort_values(by="cost", ascending=False)
        for index, row in sorted_cost.iterrows():
            print(row['cost'], row['category'], row['time'])
            print("=====================")


def total_cost():
    data = TomCsv.read_from_csv()
    if len(data) == 0:
        print("لیست خالی است.")
    else:
        total = 0
        for index, row in data.iterrows():
            total += row['cost']
        print(f"مجموع هزینه های شما:{total}")


def search_cost_time():
    data = TomCsv.read_from_csv()
    search_data = input("تاریخ رو وارد کنید(2026-12-30):")
    found = False
    total = 0
    for index, row in data.iterrows():
        if row['time'] == search_data:
            print(f"هزینه:{row['cost']}\nدسته بندی:{row['category']}\nتاریخ:{row['time']}")
            total += row['cost']
            found = True
    if not found:
        print("هزینه ای در این تاریخ یافت نشد")
    print(f"جمع هزینه ها:{total}")


def show_all_cost_category():
    categories = []
    data = TomCsv.read_from_csv()
    for index, row in data.iterrows():
        for category in categories:
            if row['category'] == category.name:
                category.total += row['cost']
                break

        else:
            category = Category(row['category'])
            category.total += row['cost']
            categories.append(category)
    for category in categories:
        print(f"{category.name}:{category.total}")


def search_cost_category():
    data = TomCsv.read_from_csv()
    search_category = input("دسته مورد نظر را وارد کنید:")
    found = False
    total = 0
    for index, row in data.iterrows():
        if row['category'] == search_category:
            print(f"هزینه:{row['cost']}\nدسته بندی:{row['category']}\nتاریخ:{row['time']}")
            total += row['cost']
            found = True

    if not found:
        print("دسته مورد نظر یافت نشد.")
    print(f"جمع هزینه ها:{total}")
