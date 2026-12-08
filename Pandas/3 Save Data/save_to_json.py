
import pandas as pd


##################-------------  Saving data to json file ---------------#####################

# We can store date to json file using .to_json() method



data = {
    "Name": ["Aftab", "Ali", "Ahmad"],
    "City": ["Layyah", "Islamabad", "Lahore"],
    "age": [18, 19, 18]
}



df = pd.DataFrame(data)

print(df)

df.to_json("output.json")