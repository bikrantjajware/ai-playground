from agents.main_agent.agent import main_agent


RESOURCE_PATH = '/Users/bikrant/projects/ai/ai_agent_playground/rnd_multi_agent/resources/'


def main():
    query = input('enter your query'.strip()) or f'''
        Research the Open-Meteo API and build a Python CLI application that:
        1. Accepts a city name from the user.
        2. Finds its latitude and longitude using the geocoding API.
        3. Fetches current weather conditions.
        4. Displays temperature, humidity, wind speed and weather conditions.
        5. Handles invalid city names, API failures and malformed responses.
        Researcher should document the API endpoints, parameters, response structures and error handling.

        Developer should implement the application using the research report, validate syntax, execute it, test edge cases and fix any issues.
        '''
    
    print(main_agent(query))


main() 