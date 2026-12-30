class Cost:
    def __init__(self, cost,category,time):
        if cost>0:
            self.cost = cost
        else:
            print("هزینه باید مثبت باشد")
        self.category = category
        self.time = time
    def show_cost(self):
        return f"cost: {self.cost}\ncategory: {self.category}\ntime: {self.time}"
