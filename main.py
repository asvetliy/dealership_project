from database import DealershipDB
from models import Car


def show_menu():
    print("\n" + "=" * 40)
    print("   🚗 CAR DEALERSHIP MANAGER")
    print("=" * 40)
    print("1. Add Car")
    print("2. View All Cars")
    print("3. Update Car")
    print("4. Delete Car")
    print("5. Search Cars")
    print("6. Exit")

    return input("Choose an option (1-6): ")


# Add
def add_car_flow():
    try:
        make = input("Enter make [String]: ")
        model = input("Enter model [String]: ")
        year = int(input("Enter year [Integer]: "))
        price = float(input("Enter price [Float]: "))
        mileage = int(input("Enter mileage [Integer]: "))

        car = Car(make, model, year, price, mileage)
        db.add_car(car)

        print(f"✅ Car added successfully with ID {car.id}")

    except ValueError:
        print("❌ Invalid input. Please enter correct data types.")


# View
def view_all_cars_flow():
    cars = db.get_all_cars()

    if not cars:
        print("No cars in the inventory.")
        return

    for car in cars:
        print(car)


# Edit
def update_car_flow():
    try:
        car_id = int(input("Enter car ID to update: "))
        car = db.get_car_by_id(car_id)

        if not car:
            print("❌ Car not found.")
            return

        print("Current details:")
        print(car)

        if new_make := input(f"Make [{car.make}]: "):
            car.make = new_make

        if new_model := input(f"Model [{car.model}]: "):
            car.model = new_model

        if new_year := input(f"Year [{car.year}]: "):
            car.year = int(new_year)

        if new_price := input(f"Price [{car.price}]: "):
            car.price = float(new_price)

        if new_mileage := input(f"Mileage [{car.mileage}]: "):
            car.mileage = int(new_mileage)

        db.update_car(car)
        print("✅ Car updated successfully.")

    except ValueError:
        print("❌ Invalid input.")


# Delete
def delete_car_flow():
    try:
        car_id = int(input("Enter car ID to delete: "))
        car = db.get_car_by_id(car_id)

        if not car:
            print("❌ Car not found.")
            return

        print(car)
        confirm = input("Are you sure you want to delete? (y/n): ")

        if confirm.lower() == "y":
            if db.delete_car(car_id):
                print("✅ Car deleted.")
            else:
                print("❌ Failed to delete.")
        else:
            print("Cancelled.")

    except ValueError:
        print("❌ Invalid input.")

# Search
def search_cars_flow():
    keyword = input("Enter search keyword: ")
    results = db.search_cars(keyword)

    print(f"\nFound {len(results)} car(s):")

    for car in results:
        print(car)


# ─────────────────────────────
# MAIN LOOP
# ─────────────────────────────
def main():
    while True:
        choice = show_menu()

        if choice == "1":
            add_car_flow()
        elif choice == "2":
            view_all_cars_flow()
        elif choice == "3":
            update_car_flow()
        elif choice == "4":
            delete_car_flow()
        elif choice == "5":
            search_cars_flow()
        elif choice == "6":
            print("Goodbye! 👋")
            break
        else:
            print("❌Invalid choice. Please enter 1–6.")


if __name__ == "__main__":
    db = DealershipDB()
    main()
    db.close()
