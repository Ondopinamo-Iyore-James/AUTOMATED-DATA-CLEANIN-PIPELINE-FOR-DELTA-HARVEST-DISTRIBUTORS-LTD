#!/usr/bin/env python
# coding: utf-8

# In[2]:


# import our library
import pandas as pd
from pathlib import Path
from datetime import datetime


# In[3]:


# Project Paths
BASE_DIR = Path.cwd()
RAW_FOLDER = BASE_DIR/"data"/"raw"
CLEAN_FOLDER = BASE_DIR/"data"/"cleaned"
COMBINE_FOLDER = BASE_DIR/"data"/"combined"
LOG_FOLDER = BASE_DIR/"data"/"logs"

# create folders if they don't exist
RAW_FOLDER.mkdir(parents=True, exist_ok=True)
CLEAN_FOLDER.mkdir(parents=True, exist_ok=True)
COMBINE_FOLDER.mkdir(parents=True, exist_ok=True)
LOG_FOLDER.mkdir(parents=True, exist_ok=True)


# In[4]:


BASE_DIR


# In[5]:


#create files
MASTER_FILE = COMBINE_FOLDER/'master_data.csv'
PROCESSED_FILE = BASE_DIR/'processed_files.txt'


# In[6]:


#creating the log function to track changes
today = datetime.today().strftime('%Y-%m-%d')
LOG_FILE = LOG_FOLDER/f'pipeline_{today}.log'
def log(message):
    time = datetime.today().strftime('%Y-%m-%d %H-%M-%S')
    msg = f'{time} {message}'
    print(msg)
    with open(LOG_FILE,'a',encoding = 'utf-8') as file:
        file.write(msg + '\n')


# In[7]:


#load processed files
if PROCESSED_FILE.exists():
    with open(PROCESSED_FILE, 'r', encoding = 'utf-8') as file:
        processed_files = set(file.read().spiltlines())
else:
    processed_files = set()


# In[8]:


processed_files


# In[9]:


#read file
all_files = list(RAW_FOLDER.glob('*.csv'))

new_files = [file for file in all_files if file.name not in processed_files]

if not (new_files):
    log('No new files found')
    exit()

    log(f'found {len(new_files)} new file(s)')
new_files


# In[10]:


#Create Table
all_data =[]

for file in all_files:
    df = pd.read_csv(file)
    all_data.append(df)


# In[11]:


all_data[19][['date', 'qty_sold']]
# all_data[19].iloc[3:6]
all_data[19]


# In[12]:


#cleaning our data
cleaned_data = []
for file in new_files:
    try:


        data = pd.read_csv(file)


        #standardize column name
        data.columns = data.columns.str.lower().str.strip().str.replace(' ', '_')
        # data.columns = [col.replace('_', '').Lower() for col in data.columns]


        #Handling missing values
        before = len(data)
        data = data.dropna()
        after = len(data)
        log(f'rows removed {before - after}')

        #Changing the text in the Ware_Housing Region to Title case, sku_code to Uppercase, Product name & category as Title case
        data['warehouse_region'] = data['warehouse_region'].str.title()
        data['sku_code'] = data['sku_code'].str.upper()
        data['product_name'] = data['product_name'].str.title()
        data['category'] = data['category'].str.title()


        # Cleaning Sku_code
        def fix_sku(d):
            s1 = d[0:3]
            s2 = d[-3:]
            answer =s1 + '_' + s2
            return answer

        data.loc[:, 'sku_code'] = data['sku_code'].apply(func=fix_sku)

        #fix the date
        # data.loc [:, 'date']=pd. to determine(arg-data['data'],ereors = 'raise', dayfirst = True, format ='mixed')
        data.loc[:, 'date_fixed']=pd.to_datetime(arg=data['date'],errors = 'coerce',dayfirst= True, format = 'mixed')
        data.drop(columns = ['date'], inplace =True)
        data.rename(columns ={'date_fixed': 'date'}, inplace = True)

        cleaned_data.append(data)
    except Exception as error:
        log(f'error processing {file.name} {error}')


# In[13]:


cleaned_data[0]


# In[14]:


#Combine all data
new_data = pd.concat(cleaned_data, ignore_index = True)


# In[15]:


#Saving the cleaned data
daily_file = CLEAN_FOLDER/f'cleaned_data_{today}.csv'
new_data.to_csv(daily_file, index = False)
log('saved cleaned data')


# In[17]:


#Create and save the master data
if MASTER_FILE.exists():
    master_data = pd.read.csv(MASTER_FILE)
    log(f'master file already exists, it contains {len(master_data)} rows')
else :
    master_data = pd.DataFrame()
    log(f'master data frame does not exist, creating a new one now')
if master_data.empty:
    master_data = new_data
else : 
    master_data = pd.concat([master_data, new_data], ignore_index = True)


#Remove duplicate from master data
before = len(master_data)
master_data = master_data.drop_duplicates()
after = len(master_data)
log(f'{before - after} rows were removed from master_data')


# In[18]:


#Save the Master Data inside the Combined Folder
master_data.to_csv(MASTER_FILE, index = False)
log(f'master_data has been saved')


# In[21]:


# Mark processed File
with open(PROCESSED_FILE, 'a', encoding = 'utf-8') as file:
    for processed in new_files:
        file.write(processed.name + '/n')
log(f'added the recently cleaned file into the processed _file.txt')
log(f'total master records: {len(master_data)}')
log(f'clean pipe completed successfully')


# In[ ]:




