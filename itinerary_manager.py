import json
from destination import Destination
from tabulate import tabulate


class ItineraryManager:
    def __init__(self):
        self.destinations = []

    def add_destination(self, destination):
        self.destinations.append(destination)

    def remove_destination(self, city_name):
        for dest in self.destinations:
            if dest.city.lower() == city_name.lower():
                self.destinations.remove(dest)
                return True
        return False

    def update_destination(self, city_name, **kwargs):
        for dest in self.destinations:
            if dest.city.lower() == city_name.lower():
                dest.update_destination(**kwargs)
                return True
        return False

    def search_destination(self, keyword):
        search_results = []
        keyword = keyword.lower()
        for dest in self.destinations:
            if keyword in dest.city.lower() or keyword in dest.country.lower() or any(
                    keyword in act.lower() for act in dest.activities):
                search_results.append(dest)
        return search_results

    def view_all_destinations(self, sort_by=None):
        if not self.destinations:
            print("No destinations found")
            return False

        if sort_by == "date":
            self.destinations.sort(key=lambda d: d.start_date)
        elif sort_by == "budget":
            self.destinations.sort(key=lambda d: d.budget)

        table = [[d.city, d.country, d.start_date, d.end_date, d.budget, ", ".join(d.activities)] for d in
                 self.destinations]
        print(tabulate(table, headers=['City', 'Country', 'Start Date', 'End Date', 'Budget(USD)', 'Activities']))

    def save_to_file(self, filename="data.json"):
        with open(filename, "w") as f:
            json.dump([vars(d) for d in self.destinations], f, indent=4)

    def load_from_file(self, filename="data.json"):
        try:
            with open(filename, "r") as f:
                data = json.load(f)
                self.destinations = [Destination(**item) for item in data]
        except FileNotFoundError:
            self.destinations = []
