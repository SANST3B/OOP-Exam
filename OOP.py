# الامتحان العملي
# Task: Tech Repair Shop Terminal
# الاسم: أنس محمد السيد ابوالعزم
# رقم الكشف: 29


print("-" * 60)
print("Welcome to our Tech Repair Shop!")

user_choice = input("1. Repair Computer\n2. Repair Mobile")
user_name = input("Please enter your name: ")
item_name = input("Please enter your device company name: ")
item_model = input("Please enter your device model: ")


class RepairItem:
    """Base class for all repair items"""

    def __init__(self, time, cost, customer_name, device_name, device_model):
        self.time = time
        self.cost = cost
        self.customer_name = customer_name
        self.device_name = device_name
        self.device_model = device_model
        self.status = "Pending"  # Default status

    def repair_done(self):
        print(f"{self.device_name} {self.device_model} has been repaired!")
        self.status = "Completed"

    def display_info(self):
        print(f"\n--- Repair Details ---")
        print(f"Customer: {self.customer_name}")
        print(f"Device: {self.device_name} {self.device_model}")
        print(f"Status: {self.status}")
        print(f"Time needed: {self.time} hours")
        print(f"Cost: ${self.cost}")
        print("-" * 30)


class Computer(RepairItem):
    """Computer repair class"""

    def __init__(self, customer_name, device_name, device_model):
        # usual time to repair computers and the usual cost
        super().__init__(
            time=3,
            cost=100,
            customer_name=customer_name,
            device_name=device_name,
            device_model=device_model,
        )
        self.repair_type = "Computer Repair"

    def install_os(self):
        print("Installing operating system...")

    def clean_hardware(self):
        print("Cleaning internal components...")


class Mobile(RepairItem):
    """Mobile phone repair class"""

    def __init__(self, customer_name, device_name, device_model):
        # usual time to repair mobiles and the usual cost
        super().__init__(
            time=1.5,
            cost=50,
            customer_name=customer_name,
            device_name=device_name,
            device_model=device_model,
        )
        self.repair_type = "Mobile Repair"

    def replace_screen(self):
        print("Replacing cracked screen...")

    def change_battery(self):
        print("Replacing battery...")


# Main program logic
if user_choice == "1":
    print("\n--- Computer Repair Selected ---")
    repair_item = Computer(user_name, item_name, item_model)

elif user_choice == "2":
    print("\n--- Mobile Repair Selected ---")
    repair_item = Mobile(user_name, item_name, item_model)

else:
    print("Invalid choice!")
    exit()

# Show repair details
repair_item.display_info()

# Perform repair based on type
print("Starting repair process...")
if isinstance(repair_item, Computer):
    repair_item.clean_hardware()
    repair_item.install_os()
elif isinstance(repair_item, Mobile):
    repair_item.replace_screen()
    repair_item.change_battery()

# Complete the repair
repair_item.repair_done()

print(f"\nThank you {user_name}! Your device is ready!")
print("-" * 60)
