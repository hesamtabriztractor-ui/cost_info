from project.helper.cost_helper import add_cost, show_costs, total_cost, search_cost_time, show_all_cost_category, \
    search_cost_category
from project.menu.cost_menu import show_menu, get_menu
costs=[]

while True:
    show_menu()
    menu=get_menu()
    match menu:
        case 1:
            add_cost(costs)
        case 2:
            show_costs()
        case 3:
            total_cost()
        case 4:
            search_cost_time()
        case 5:
            show_all_cost_category()
        case 6:
            search_cost_category()
        case 7:
            break
        case _:
            print("لطفا منو را بدرستی وارد کنید.")
