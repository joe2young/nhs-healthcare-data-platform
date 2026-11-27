#STEP 1: READ PATIENTS RECORDS
from pathlib import Path
#Locate the patient data
data_path= Path.home() /"Downloads"/ "synthea_sample_data_csv_nov2021" / "csv"/ "patients.csv"

#checking if python can find the file 
print("data found: ", data_path.exists())


import pandas as pd
#read the patient dataset 
patients= pd.read_csv(data_path)

#count the number of records and columns 
print("Number of patient_records: ",len(patients) )
print("Number of columns: ", len(patients.columns))

#display column names
print("\n Column names ")
print(patients.columns.tolist())

#STEP 2 CHECK THE DATA QUALITY

#Check missing value for each column
print("\nmissing values: ")
print(patients.isnull().sum())

#check for duplicated patients ids
duplicated_ids= patients["Id"].duplicated().sum()
print(f"\nDuplicated IDS: {duplicated_ids}")

#check for number of unique patients ID
unique_patients= patients["Id"].nunique()
print(f"Unique patients Ids: {unique_patients}")


#STEP 3 CHECK DATA TYPE
#check data type for each column
print("\n Dattypes: ")
print(patients.dtypes)