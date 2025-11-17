class Beverage:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = float(price)

    def vend(self):
        return f"Enjoy your {self.name}!"

class Cola(Beverage):
    def __init__(self):
        super().__init__("Cola", 1.50)

class Water(Beverage):
    def __init__(self):
        super().__init__("Water", 1.00)

class Tea(Beverage):
    def __init__(self):
        super().__init__("Tea", 1.25)

class Coffee(Beverage):
    def __init__(self):
        super().__init__("Coffee", 1.75)

class Juice(Beverage):
    def __init__(self):
        super().__init__("Juice", 2.00)

class Lemonade(Beverage):
    def __init__(self):
        super().__init__("Lemonade", 1.85)

class VendingMachine:
    def __init__(self):
        # six beverage choices
        self.slots = {
            1: Cola(),
            2: Water(),
            3: Tea(),
            4: Coffee(),
            5: Juice(),
            6: Lemonade(),
        }

    def display(self):
        print("\nAvailable beverages:")
        for slot in sorted(self.slots):
            bev = self.slots[slot]
            print(f"{slot}. {bev.name} - ${bev.price:.2f}")

    def run(self):
        # main loop: never stops
        while True:
            self.display()
            sel = input("Select item (1-6): ").strip()
            try:
                slot = int(sel)
            except ValueError:
                print("Invalid selection. Please enter a number 1-6.")
                continue
            if slot not in self.slots:
                print("Invalid selection. Please enter a number 1-6.")
                continue

            bev = self.slots[slot]
            price = bev.price
            total = 0.0
            # collect money until price met
            while total < price:
                remaining = price - total
                entry = input(f"Insert money (${remaining:.2f} remaining): ").strip()
                try:
                    amt = float(entry)
                except ValueError:
                    print("Invalid amount. Please enter a number like 0.25 or 1")
                    continue
                if amt <= 0:
                    print("Please insert a positive amount.")
                    continue
                total += amt

            # vend
            print(bev.vend())
            if total > price:
                change = total - price
                print(f"Change: ${change:.2f}")

def main():
    vm = VendingMachine()
    vm.run()
if __name__ == '__main__':
    main()