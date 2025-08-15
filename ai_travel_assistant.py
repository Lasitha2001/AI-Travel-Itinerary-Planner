from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

class AITravelAssistant:
    def __init__(self):
        api_key = os.environ.get("OPENAI_API_KEY")
        self.client = OpenAI(api_key=api_key)

    def generate_itinerary(self, destination):
        prompt = f"""
        Create a daily travel itinerary for {destination.city}, {destination.country}
        from {destination.start_date} to {destination.end_date}.
        Budget: {destination.budget} USD.
        Activities: {', '.join(destination.activities)}.
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o",
                messages=[{"role": "user", "content": prompt}],
            )

            return response.choices[0].message.content

        except Exception as e:
            print(f"Error getting respond from openai: {e}")

    def generate_budget_trips(self, destination):
        prompt = f"Give me budget-saving travel tips for visiting {destination.city}, {destination.country}."
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o",
                messages=[{"role": "user", "content": prompt}],
            )

            return response.choices[0].message.content

        except Exception as e:
            print(f"Error getting respond from openai: {e}")
