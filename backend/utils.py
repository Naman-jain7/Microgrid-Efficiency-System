import requests
import os # Necessary for os.getenv

def get_temp():
    """
    Fetches the current temperature for Patiala using environment variable for API key.

    Returns:
        The temperature as a float, or a dictionary containing an error message.
    """
    city = "Patiala"
    
    # *** CORRECT BASE URL for current weather data ***
    BASE_URL = "http://api.openweathermap.org/data/2.5/weather" 
    
    api_key = os.getenv("OPENWEATHERMAP_API_KEY")
    
    if not api_key:
        # Note: If running this outside Django, ensure the environment variable is set.
        return {'error': 'API key missing. Set OPENWEATHERMAP_API_KEY environment variable.'}
    
    params = {
        'q': city,
        'appid': api_key,
        'units': 'metric'
    }
    
    try:
        # 1. Make the API request
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)
        
        # 2. Parse JSON response
        data = response.json()
        
        # 3. Extract temperature (will only succeed if BASE_URL is correct)
        temperature = data.get("main", {}).get("temp")
        
        if temperature is not None:
            # Return ONLY the temperature (float)
            return temperature
        else:
            return {"error": f"Could not extract temperature data from API response for {city}."}

    except requests.exceptions.HTTPError as e:
        if response.status_code == 404:
            return {"error": f"City '{city}' not found in the weather database."}
        elif response.status_code == 401:
            return {"error": "Invalid API Key. Check your OpenWeatherMap key."}
        else:
            return {"error": f"HTTP error during request: {e}"}
            
    except requests.exceptions.RequestException as e:
        return {"error": f"Connection error: {e}"}
    except Exception as e:
        return {"error": f"An unexpected error occurred: {e}"}