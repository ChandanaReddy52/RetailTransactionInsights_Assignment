#Importing necessary libraries to handle data manipulation and visualization
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os
import ast


#---------------------------Config-----------------------------#
#Adding a config block to read the dataset, assuming its in the same directory
#Incase if csv file is not in the same directory change the path here
CSV_PATH = 'Retail_Transactions_Dataset.csv'
OUT_DIR = 'retail_analysis_outputs'
os.makedirs(OUT_DIR, exist_ok=True)


#---------------------------Loading the Dataset-----------------------------#
#Loading the dataset into a pandas DataFrame
data = pd.read_csv(CSV_PATH)

#Ensuring numeric columns are truly numeric
data['Total_Cost'] = pd.to_numeric(data['Total_Cost'], errors='coerce')
data['Total_Items'] = pd.to_numeric(data['Total_Items'], errors='coerce')

print("\nTotal_Cost NaNs after coercion:\n", data['Total_Cost'].isna().sum())
print("\nTotal_Items NaNs after coercion:\n", data['Total_Items'].isna().sum())

#Initial data overview
print("\nBasic information of dataset:\n")
data.info()
print("\nDisplays first five records of dataset:\n",data.head())
print("\nAny Null values of dataset:\n",data.isnull().sum())
print("\nStatistical summary of dataset:\n",data.describe())


#---------------------------Task 1: Data Preparation-----------------------------#
print("TASK 1 — Data Preparation")
#Parse and convert the Date column into an appropriate format.
data['Date'] = pd.to_datetime(data['Date'], errors='coerce')

#Creating new columns for Year, Month, MonthName, DayOfWeek
data['Year'] = data['Date'].dt.year
data['Month'] = data['Date'].dt.month
data['MonthName'] = data['Date'].dt.strftime('%b')
data['DayOfWeek'] = data['Date'].dt.day_name()


#----------------------------*******************-----------------------------#

#Standardizing the Discount_Applied column to boolean values
#Checking unique values in Discount_Applied column
print("\nUnique Discount_Applied values BEFORE:", data['Discount_Applied'].unique()) 

#If dataset contain "Yes"/"No" or strings ("True", "False") instead of boolean values
    #Standardizing the Discount_Applied column to boolean values
data['Discount_Applied'] = data['Discount_Applied'].astype(str).str.lower().map(
    {'yes': True, 'no': False, 'true': True, 'false': False}).fillna(False)

print("Unique Discount_Applied values AFTER:", data['Discount_Applied'].unique())


#----------------------------*******************-----------------------------#

#Product column Standardization to list type
#In my dataset product is stored as strings that looks like a list.
#Using ast.literal_eval() to safely evaluate the string to check Python literal of the column
    
def safe_parse_product(x):
    if pd.isna(x):
        return []   #in case of no product info
    try:
        parsed = ast.literal_eval(x)
        if isinstance(parsed, (list, tuple)):
            return list(parsed) #list/tuple → return it as a list
        else:
            return [str(parsed)] #other types → convert to string and return as single-item list
    except Exception:
        #If parsing fails -> fallback logic splitting by comma
        return [p.strip().strip("[]'\"") for p in str(x).split(',') if p.strip()!='']

data['Product_List'] = data['Product'].apply(safe_parse_product) #renaming the new column as Product_List
print("\nParsed Product_List head display:\n", data['Product_List'].head())


#----------------------------*******************-----------------------------#

#For product-level analysis, we need to explode the Product_List column
#Since each transaction can have multiple products, we will explode the list into multiple rows
# Step 1: explode
data_products = data.explode('Product_List').copy()

# Step 2: rename col
data_products.rename(columns={'Product_List': 'Product_Exp'}, inplace=True)

# Step 3: ensure column is string -> cleaning any leading/trailing spaces
data_products['Product_Exp'] = data_products['Product_Exp'].astype(str).str.strip()
print("\nExploded Product Dataset:\n",data_products.head())

#Step 4: droping rows where explosion produced empty / NaN product
data_products = data_products[~data_products['Product_Exp'].isin(['', 'nan', 'None'])]




#---------------------------Task 2: Basic Exploration-----------------------------#

#Printing basic answers
print("TASK 2 — Basic Exploration")
print("Total transactions:", len(data))
print("Unique customers:", data['Customer_Name'].nunique())
print("\nTop 5 products (product : count):\n", data_products['Product_Exp'].value_counts().head(5))
print("\nCities by transaction counts (top 10):\n", data['City'].value_counts().head(10).to_string())




#---------------------------Task 3: Customer Behaviour Analysis-----------------------------#

#Average spend by customer category
    #using groupby to calculate mean total cost per category
avg_spend_cat = data.groupby('Customer_Category')['Total_Cost'].mean().sort_values(ascending=False)

#Payment method preferences by category
    #using crosstab to find percentage distribution of payment methods within each customer category
payment_pref = pd.crosstab(data['Customer_Category'], data['Payment_Method'], normalize='index') * 100

# Average number of items bought per transaction per store type
avg_items_per_store = data.groupby('Store_Type')['Total_Items'].mean()

print("\n------ TASK 3 RESULTS ---")
print("\nAvg Spend per Customer Category:\n", avg_spend_cat)
print("\nPayment Method Preference (%):\n", payment_pref)
print("\nAvg Items per Store Type:\n", avg_items_per_store)




#---------------------------Task 4: Promotion & Discount Impact-----------------------------#

# Avg cost of transactions discount applied vs no discount
avg_cost_dis = data.groupby('Discount_Applied')['Total_Cost'].mean()

# Avg items purchased for different promotion types.
avg_items_by_promo = data.groupby('Promotion')['Total_Items'].mean()

# Most effective promotion type in terms of increasing total cost
avg_cost_by_promo = data.groupby('Promotion')['Total_Cost'].mean()

print("\n------ TASK 4 RESULTS -------")
print("\nAvg Cost (Discount Vs No Discount):\n", avg_cost_dis)
print("\nAvg Items by Promotion:\n", avg_items_by_promo)
print("\nHighest avg total Cost by Promotion:\n", avg_cost_by_promo)




#---------------------------Task 5: Seasonality Trends-----------------------------#

#Total revenue and avg spend per season
revenue_by_season = data.groupby('Season')['Total_Cost'].sum().sort_values(ascending=False)
avg_spend_per_season = data.groupby('Season')['Total_Cost'].mean().sort_values()

#Revenue distribution across store types within each season.
    #Using pivot table to summarize revenue by season and store type at the same time
seasonal_store_revenue = pd.pivot_table(
    data,
    index='Season',
    columns='Store_Type',
    values='Total_Cost',
    aggfunc='sum',
    fill_value=0
)

#Revenue distribution for products categories within each season.
#Checking top products per season (frequency)
prod_seasonal_freq = (
    data_products
    .groupby(['Season', 'Product_Exp'])['Transaction_ID']
    .count()
    .reset_index()
    #Since we are counting Transaction_IDs, renaming the column to 'Transaction_ID_Count' for readability
    .rename(columns={'Transaction_ID': 'Transaction_ID_Count'})
)

#Sorting within each season and get top 5 products
top_prod_seasonal_freq = (
    prod_seasonal_freq.sort_values(['Season', 'Transaction_ID_Count'], ascending=[True, False])
    .groupby('Season')
    .head(5)
)

print("\n-------- TASK 5 RESULTS ------------")
print("Highest Total Revenue by Season:\n", revenue_by_season)
print("\nRevenue by Season and Store Type:\n",seasonal_store_revenue)
print("\nTop Products per Season (by freq):", top_prod_seasonal_freq)

print("\nAverage Spending per Season:",avg_spend_per_season)
# Visualization: Average Spending per Season
    #Seasons are nominal limited categories - using bar plot for better clarity

fig, axis = plt.subplots(figsize=(8,5))
avg_spend_plot = axis.barh(avg_spend_per_season.index, avg_spend_per_season.values)

#We can use Matplotlib's built-in label engine to add counts on top of bars
    #This handles spacing more gracefully also works reliably even when range of the value changes
axis.bar_label(avg_spend_plot, padding=4, fontsize=9)


#Adding title and labels
axis.set_title("Average Spending per Season", fontsize=14, weight='semibold')
axis.set_xlabel("Avg Total Cost")
axis.set_ylabel("Season")

#Adding grid lines for x-axis for better readability
axis.grid(axis='x', linestyle='--', linewidth=0.5, alpha=0.6)
#Adjusting the spacing for plot to fit inside the figure area
plt.tight_layout() 
#Saving the figure to output directory
fig_path = os.path.join(OUT_DIR, 'avg_spending_per_season.png')
fig.savefig(fig_path, dpi=150, bbox_inches='tight')
plt.show()




#----------------------------------Task 6: Visualisation Dashboard-----------------------------#

#Bar plot of the number of transactions per city 
    #Choosing bar plot as we are comparing counts across categories (cities)
city_trans_counts = data['City'].value_counts().sort_values(ascending=True)  # sort ascending for horizontal bar

fig, axis = plt.subplots(figsize=(10,6))
bar_plot = axis.barh(city_trans_counts.index, city_trans_counts.values)

#Using Matplotlib's built-in label engine to add counts on top of bars
axis.bar_label(bar_plot, padding=4, fontsize=9)


axis.set_title("Number of Transactions per City", fontsize=14, weight='semibold')
axis.set_xlabel("Transaction Count")
axis.set_ylabel("City")
#adding grid lines for x-axis for better readability
axis.grid(axis='x', linestyle='--', linewidth=0.5, alpha=0.6)
plt.tight_layout()
#Saving the figure to output directory
fig_path = os.path.join(OUT_DIR, 'transactions_per_city_horizontal.png')
fig.savefig(fig_path, dpi=150, bbox_inches='tight')
plt.show()

#----------------------------*******************-----------------------------#

#Pie chart showing distribution of payment methods
    #It is suitable here as we showing a proportion breakdown of a single variable (payment methods)
    #And the categories are few and clear, so pie charts are visually effective here.

payment_cnt = data['Payment_Method'].value_counts()

fig, axis = plt.subplots(figsize=(7,7))
wedges, texts, autotexts = axis.pie(
    payment_cnt.values,
    labels=payment_cnt.index,
    autopct=lambda pct: f"{pct:.1f}%" if pct >= 1 else "<1%",
    startangle=140
)

#Adjusting font sizes for better readability -> makes labels legible
for t in texts: t.set_fontsize(9)
for a in autotexts: a.set_fontsize(9)

axis.set_title("Distribution of Payment Methods", fontsize=12)
axis.axis('equal') #Equal aspect ratio ensures that pie is drawn as a circle.
plt.tight_layout()
fig_path = os.path.join(OUT_DIR, 'payment_method_distribution.png')
fig.savefig(fig_path, dpi=150, bbox_inches='tight')
plt.show()


#----------------------------*******************-----------------------------#

#Line chart of monthly revenue trends (grouped by year)
    #Best suited for showing trends over time, allowing easy comparison across years

#Calculating monthly revenue grouped by year
monthly_revenue = data.groupby(['Year','Month'])['Total_Cost'].sum().reset_index()

#Using Pivot to show each year as a separate line
monthly_pivot = monthly_revenue.pivot(index='Month', columns='Year', values='Total_Cost').fillna(0)

#Ensuring months 1 to 12 in index
monthly_pivot = monthly_pivot.reindex(range(1,13), fill_value=0)

#Sorting columns (years) for consistent color mapping
monthly_pivot = monthly_pivot.reindex(sorted(monthly_pivot.columns), axis=1)

fig, axis = plt.subplots(figsize=(10,6))

for i, year in enumerate(monthly_pivot.columns):
    
    y = monthly_pivot[year].values
    axis.plot(monthly_pivot.index, y, marker='o', linewidth=2, label=str(year))
    
    #Annotate the peak point for the year (if > 0)
    if y.max() > 0:
        peak = int(np.nanargmax(y))  # index of month with peak revenue
        axis.annotate(f"{y[peak]:,.0f}",
                    xy=(monthly_pivot.index[peak], y[peak]),
                    xytext=(0,8),
                    textcoords='offset points',
                    ha='center',
                    fontsize=8)

#Adding legend outside the plot area
axis.legend(title='Year', loc='center left', bbox_to_anchor=(1.02, 0.5))
axis.set_title("Monthly Revenue Trends by Year", fontsize=12)
axis.set_xlabel("Month")
axis.set_ylabel("Total Revenue")
axis.set_xticks(range(1,13)) #setting x-ticks to represent months 1-12, ensures exact numeric ticks appeareance
axis.set_xticklabels(['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])
axis.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
fig_path = os.path.join(OUT_DIR, 'monthly_revenue_trends.png')
fig.savefig(fig_path, dpi=150, bbox_inches='tight')
plt.show()


#----------------------------*******************-----------------------------#
#Heatmap showing revenue by season and customer category
    #Effective for visualizing matrix-like data, showing patterns across two categorical variables

#Pivot -> rows = Season, columns = Customer Category
season_cust_rev = data.pivot_table(
    index='Season',
    columns='Customer_Category',
    values='Total_Cost',
    aggfunc='sum',
    fill_value=0
)

fig, axis = plt.subplots(figsize=(10,6))

#Using 'YlGnBu' colormap for better visual distinction
im = axis.imshow(season_cust_rev.values, aspect='auto', cmap='YlGnBu') 
#Adding color bar to indicate scale
cbar = fig.colorbar(im, ax=axis, orientation='vertical')
cbar.ax.set_ylabel('Total Revenue', rotation=270, labelpad=12)

#Setting ticks and labels
axis.set_xticks(np.arange(len(season_cust_rev.columns)))
axis.set_xticklabels(season_cust_rev.columns, rotation=45, ha='right', fontsize=9)
axis.set_yticks(np.arange(len(season_cust_rev.index)))
axis.set_yticklabels(season_cust_rev.index, fontsize=10)

#Annotating each cell with the revenue value
for i in range(season_cust_rev.shape[0]):
    for j in range(season_cust_rev.shape[1]):
        val = season_cust_rev.iloc[i, j]
        txt = f"{val:,.0f}" if val >= 1000 else f"{val:.0f}"
        axis.text(j, i, txt, ha='center', va='center', fontsize=9, color='black')

#Adding title
axis.set_title("Revenue by Season and Customer Category", fontsize=12)
plt.tight_layout()

#Saving the figure to output directory
fig_path = os.path.join(OUT_DIR, 'heatmap_revenue_season_customer.png')
fig.savefig(fig_path, dpi=150, bbox_inches='tight')
plt.show()
