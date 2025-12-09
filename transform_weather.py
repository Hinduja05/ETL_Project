# import pandas as pd
# import json
# import glob   # it will find the patterns
# import os

# #create afunction to transform and save the tranformed data
# def transform_weather_data():
#     os.makedirs("../data/staged",exist_ok=True)
#     latest_file=sorted(glob.glob("../data/raw/weather_*.json"))[-1]
#     with open(latest_file,"r") as f:
#         data=json.load(f)
#     hourly=data["hourly"]
#     df=pd.DataFrame({
#         "time":hourly["time"],
#         "temperature_C":hourly["temperature_C"],
#         "humidity_percent":hourly["relative_humidity_2m"],
#         "wind_speed_kmph":hourly["wind_speed_10m"]

#     })
# #adding two additional columns
#     df["city"]="Hyderabad"
#     df["extracted_at"]=pd.Timestamp.now()
#     output_path="../data/staged/weather_cleaned.csv" #making it as csv file
#     df.to_csv(output_path,index=False)
#     print(f"Transformed {len(df)} weather records saved to: {output_path}")
#     return df
# if __name__=="__main__": #  can be execute maually
#     transform_weather_data()
# scripts/transform_weather.py

import pandas as pd
#pandas is used for data manipulation and analysis
import json
#json is used for handling JSON data
import glob
#glob is used for file pattern matching
from pathlib import Path
#pathlib is used for filesystem path manipulations
import os
#os is used for interacting with the operating system
from dotenv import load_dotenv
#dotenv is used for loading environment variables from a .env file
from supabase import create_client, Client
#supabase is used for interacting with Supabase services

def transform_weather_data():
    
    os.makedirs("../data/staged",exist_ok=True)
    #os.makedirs creates the directory ../data/staged if it doesn't exist
    #exists_ok=True prevents raising an error if the directory already exists
    
    latest_file=sorted(glob.glob("../data/raw/weather _*.json"))[-1]
    #latest_file finds the most recent weather data file in the ../data/raw directory


    
    with open(latest_file,'r') as f:
        # Open the latest weather data file for reading
        data=json.load(f)
    
    hourly=data["hourly"]
    # Extract the hourly weather data from the JSON structure
    
    df=pd.DataFrame({
        "time":hourly["time"],
        "temperature_C":hourly["temperature_2m"],
        "humidity_percent":hourly["relative_humidity_2m"],
        "windy_speed_kmph":hourly["wind_speed_10m"]
        
    })
    # Create a DataFrame with selected weather parameters
    # "time" column contains timestamps
    # "temperature_C" column contains temperature in Celsius
    # "humidity_percent" column contains relative humidity in percentage
    # "windy_speed_kmph" column contains wind speed in kilometers per hour
    
    df['city']='Hyderabad'
    # Add a new column 'city' with the value 'Hyderabad' for all rows
    df['extracted_at']=pd.Timestamp.now()
    # Add a new column 'extracted_at' with the current timestamp for all rows
        
    #output path
    output_path=Path("../data/staged/weather_cleaned.csv")
    df.to_csv(output_path,index=False)
    # Save the cleaned DataFrame to a CSV file in the ../data/staged directory without the index column
    #index=False prevents writing row indices to the CSV file
    
    print(f"Transformed data saved to {len(df)} weather records at {output_path}")
    # Print a message indicating the number of records saved and the output file path
    
    return df
    # Return the cleaned DataFrame
    
if __name__ == "__main__":
    transform_weather_data()
    
    
    