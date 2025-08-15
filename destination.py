class Destination:
    # Constructor
    def __init__(self, city, country, start_date, end_date, budget, activities):
        self.city = city
        self.country = country
        self.start_date = start_date
        self.end_date = end_date
        self.budget = budget
        self.activities = activities

    # Update method
    def update_destination(self, city=None, country=None, start_date=None, end_date=None, budget=None, activities=None):
        if city: self.city = city
        if country: self.country = country
        if start_date: self.start_date = start_date
        if end_date: self.end_date = end_date
        if budget: self.budget = budget
        if activities: self.activities = activities

    # Print Method
    def __str__(self):
        return (f"{self.city}, {self.country} | From {self.start_date} to {self.end_date} | {self.budget} USD | "
                f"Activities: {', '.join(self.activities)}")

