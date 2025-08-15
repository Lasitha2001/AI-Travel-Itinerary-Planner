from destination import Destination
from itinerary_manager import ItineraryManager
from ai_travel_assistant import AITravelAssistant
from datetime import datetime

def validate_date(date):
    try:
        datetime.strptime(date, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def validate_budget(budget):
    try:
        value = float(budget)
        return value > 0
    except ValueError:
        return False

def get_activities():
    activities = []
    while True:
        activity = input("Enter an activity (or press Enter to stop): ").strip()
        if activity == '' and len(activities) > 0:
            break
        elif activity == "" and len(activities) == 0:
            print("Please enter at least one activity.")
        else:
            activities.append(activity)
    return activities


def main():
    manager = ItineraryManager()
    ai_assistant = AITravelAssistant()

    # Load saved destination at start
    manager.load_from_file()

    while True:
        print("\n--- Travel Itinerary Planner ---")
        print("1. Add Destination")
        print("2. Remove Destination")
        print("3. Update Destination")
        print("4. View All Destinations")
        print("5. Search Destination")
        print("6. AI Travel Assistance")
        print("7. Save Itinerary")
        print("8. Load Itinerary")
        print("9. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == '1':
            city = input("City: ").strip()
            country = input("Country: ").strip()

            while True:
                start_date = input("Start Date (YYYY-MM-DD): ").strip()
                if validate_date(start_date):
                    break
                print("Invalid date format. Please use YYYY-MM-DD.")

            while True:
                end_date = input("End Date (YYYY-MM-DD): ").strip()
                if validate_date(end_date):
                    break
                print("Invalid date format. Please use YYYY-MM-DD.")

            while True:
                budget_input = input("Budget (USD): ").strip()
                if validate_budget(budget_input ):
                    budget = float(budget_input )
                    break
                print("Budget must be a positive number.")

            activities = get_activities()

            dest = Destination(city, country, start_date, end_date, budget, activities)
            manager.add_destination(dest)
            print(f"{city} added successfully.")

        elif choice == '2':
            city = input("Enter city name to remove: ").strip()
            if manager.remove_destination(city):
                print(f"{city} removed successfully.")
            else:
                print("Destination does not exist.")

        elif choice == '3':
            city = input("Enter city name to update: ").strip()
            print("Leave blank for fields you don't want to update.")
            new_city = input("New City: ").strip() or None
            new_country = input("New Country: ").strip() or None

            while True:
                new_start_date = input("New Start Date: ").strip()
                if not new_start_date or validate_date(new_start_date):
                    new_start_date = new_start_date or None
                    break
                print("Invalid date format.")

            while True:
                new_end_date = input("New End Date: ").strip()
                if not new_end_date or validate_date(new_end_date):
                    new_end_date = new_end_date or None
                    break
                print("Invalid date format.")

            while True:
                new_budget = input("New Budget (USD): ").strip()
                if not new_budget or validate_budget(new_budget):
                    new_budget = float(new_budget) if new_budget else None
                    break
                print("Invalid date format.")

            new_activities = None
            activity_action = input("Do you want to (C)change activities, (A)add activities, or (Enter)none? ").strip().lower()

            if activity_action == 'c':
                print("Enter new activities:")
                new_activities = get_activities()
            elif activity_action == 'a':
                current_activities = None
                for dest in manager.destinations:
                    if dest.city.lower() == city.lower():
                        current_activities = dest.activities.copy()
                        break
                if current_activities is None:
                    print("Destination not found. Activities can't be changed.")
                else:
                    print("Enter activities to ADD:")
                    added_activities = get_activities()
                    new_activities = current_activities + added_activities

            else:
                new_activities = None

            if manager.update_destination(city, city=new_city, country=new_country, start_date=new_start_date,
                                          end_date=new_end_date, budget=new_budget, activities=new_activities):
                print("Destination updated successfully.")
            else:
                print("Destination does not exist.")

        elif choice == '4':
            if not manager.destinations:
                print("No destinations to display.")
                continue

            print("\nSort by:")
            print("1. Start Date")
            print("2. Budget")
            print("3. No Sorting")
            sort_choice = input("Enter your choice: ").strip()

            if sort_choice == '1':
                manager.view_all_destinations(sort_by="date")
            elif sort_choice == '2':
                manager.view_all_destinations(sort_by="budget")
            else:
                manager.view_all_destinations()

        elif choice == '5':
            keyword = input("Enter keyword to search: ").strip()
            result = manager.search_destination(keyword)
            if result:
                for r in result:
                    print(r)
            else:
                print("No results found.")

        elif choice == '6':
            if not manager.destinations:
                print("No destinations found. Please add one first.")
                continue
            city = input("Enter city for AI assistance: ").strip()
            found = None
            for d in manager.destinations:
                if d.city.lower() == city.lower():
                    found = d
                    break

            if found:
                print("\n==== AI Generated Itinerary ===")
                print(ai_assistant.generate_itinerary(found))
                print("\n=== Budget Tips ===")
                print(ai_assistant.generate_budget_trips(found))
            else:
                print("Destination not found.")

        elif choice == '7':
            manager.save_to_file()
            print("Itinerary saved successfully.")

        elif choice == '8':
            manager.load_from_file()
            print("Itinerary loaded successfully.")

        elif choice == '9':
            manager.save_to_file()
            print("Exiting...Itinerary saved successfully.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == '__main__':
    main()
