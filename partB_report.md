# 📘 Week 4: Graded Mini Project  
*Part A: City Library Management System (to be added later)*  
*Part B: Retail Transaction Insights*

**Course:** IITM Pravartak - Professional Certificate Program in Agentic AI & Applications  
**Assignment:** Graded Mini Project (Part A & B)  
**Student Name:** **B. Chandana**  
**Email:** reddychandana52@gmail.com  
**Submission Date:** 25-11-2025  

---

<div style="page-break-after: always;"></div>

## 📑 Table of Contents

- [Introduction](#introduction)  
- [Problem Statement / Requirements](#problem-statement--requirements)  
- [System Design / Approach](#system-design--approach)  
- [Code Overview](#code-overview)  
- [Results & Insights](#results--insights)  
- [Conclusion](#conclusion)  
- [Reflection & Learnings](#reflection--learnings)

---

<div style="page-break-after: always;"></div>

## 🧾 Part B: Retail Transaction Insights

---

## 1. Introduction

Retail stores collect a lot of transaction data every day, and this data can actually tell us interesting things — like when customers shop more, which products are popular, which customer group spends more, or if discounts make any difference.

For this project, I used the given retail transaction dataset and worked on it using Python (Pandas, NumPy, and Matplotlib). I cleaned the data, explored it, and created different visualizations to understand patterns in spending, seasons, customer categories, promotions, and revenue trends.

The main idea of this project is to convert raw transaction data into useful insights that can help the business make better decisions.

---

## 2. Problem Statement / Requirements

The main goal of Part-B assignment was to analyze the dataset and answer key business questions such as:

- how spending changes based on customer category  
- which products and cities are most active  
- whether promotions increase spending  
- seasonal spending patterns  
- payment method preferences  

The dataset contains transaction details, date and season info, customer category, product details, promotions, total cost, store type, and payment method.

The expected output was to clean the data, explore it, generate visuals, and explain the insights based on those visuals.

---

## 3. System Design / Approach

Since I'm still learning Python and data analysis, I completed this project step-by-step rather than writing everything at once.I followed the structure given in the assignment and also applied the concepts taught in python class by Professor - Sahil. Working on previous practice exercises in Vocadium Lab helped me understand how to clean data, check formats, and explore it before jumping into visualizations.

I started by loading the dataset and checking the columns, missing values, and data types. Then I converted the `Date` column properly and extracted extra fields like Month, Year, Day Name, etc., so I could do seasonal and time-based analysis.

The `Discount_Applied` column already had True/False values, but I still standardized it because in real datasets the format may not always be consistent.  
Same for the `Product` column — it was stored like a text list, so I converted it to an actual list and exploded it so each product would appear individually.

After the dataset was clean and structured, I used:

- `groupby()`  
- `value_counts()`  
- `pivot tables`  
- `crosstab`  

to answer the business questions.  
Then I built the visualizations like bar charts, pie chart, line chart, and heatmap to make the results easier to read.

Working through this helped me understand how a data analyst approaches a dataset — clean → explore → visualize → interpret.

---

<div style="page-break-after: always;"></div>

## 4. Code Overview

I ran the code task-by-task while checking results in the terminal and plotting outputs to confirm everything was working.This helped me understand what each part of the code was doing, fix issues quickly, and confirm that the output matched the expectations from the assignment instructions.

---

###  Setup and Imports  

Before starting the analysis, I imported the necessary Python libraries and created a basic configuration setup. This included defining the file path for the dataset and creating an output folder where I later saved all the generated graphs.

This step helps keep the script organized and makes it easier to change file locations in the future without modifying every line of code.

📸 Code Screenshot:  
![Imports and Config Code](images/imports_config.png)

---

###  Task 1 — Data Preparation

In this step, I loaded the dataset using pandas and explored its structure. I checked for missing values, incorrect data types, and overall dataset shape as a part of initial analysis.(Please note that i'm not including this initial analysis output screenshots as it is not a part of requirement and the data is big and can be messy for the representation)

Then I formatted the Date column and extracted new columns like Year, Month, Month Name, and Day of Week so that I could analyze the data based on time patterns.

I also standardized the Discount_Applied column. Even though the values were already in True/False format, I still normalized it because in real datasets, formats are not always clean. Doing this step makes the code more reliable for future or similar datasets.

The product column was stored as a string that looked like a list, so I converted it into an actual list and then exploded it so each product would have its own row. This step was important to correctly analyze product frequency.

📸 Code Used:  
![Task 1 Code](images/task1_code.png)

📸 Output:  
![Task 1 Output](images/task1_output.png)

---

###  Task 2 — Basic Exploration

After preparing the dataset, I explored it to get an overview. In this part, I calculated:

- total transactions  
- unique customers  
- most purchased products  
- cities with highest activity  

📸 Code Screenshot:  
![Task 2 Code](images/task2_code.png)

📸 Output:  
![Task 2 Output](images/task2_output.png)

---

###  Task 3 — Customer Behaviour Analysis

Explored spending patterns across different customer categories and checked if certain groups preferred specific payment methods. I also calculated the average no. of items purchased based on store type.

Functions like groupby() and crosstab() helped in answering these questions.

📸 Code Screenshot:  
![Task 3 Code](images/task3_code.png)

📸 Output:  
![Task 3 Output](images/task3_output.png)

---

###  Task 4 — Promotion & Discount Impact

In this part, I compared spending between transactions where discounts were applied and where no discounts were used. I also analyzed how different promotion types affected item quantity and total spending.

This helped in understanding whether promotions were actually adding value or not.  

📸 Code Screenshot:  
![Task 4 Code](images/task4_code.png)

📸 Output:  
![Task 4 Output](images/task4_output.png)

---

###  Task 5 — Seasonality Trends

Here, I calculated revenue by season and analyzed which seasons had the highest spending. I also extracted top products for each season and checked how revenue varied across store types.

This step helped identify patterns like peak shopping seasons.

📸 Code Screenshot:  
![Task 5 Code](images/task5_code.png)

📸 Output:  
![Task 5 Output](images/task5_output.png)

####  Avg Spending per Season

Here, I have also calculated the average spending per transaction for each season to understand if people spend more in a specific time of the year. The visualization below shows this comparison:

📸 Code Screenshot:  
![Task 5 Subcode](images/task5_subcode.png)

📸 Visualization:  
![Task 5 Subcode Output](images/task5_output2.png)
![Average Spending per Season](images/avg_spending_per_season.png)

---

###  Task 6 — Visualization Dashboard

Finally, I created a set of visualizations to summarize the findings. These included:

- Bar chart for no of transactions per city
- Pie chart for payment method distribution
- Line chart for monthly revenue trend
- Heatmap for revenue by season and customer category

At first, these charts only displayed in pop-up windows, but later I added functionality to save them into a folder so I could use them in the final report.

#### Number of transactions per city:

📸 Code Used:

![Task 6 Subcode1](images/task6_subcode1.png)

📸 Graph Screenshot:

![Transactions Per City](images/transactions_per_city_horizontal.png)


#### Payment method distribution:

📸 Code Used:

![Task 6 Subcode2](images/task6_subcode2.png)

📸 Graph Screenshot:

![Payment Method Pie Chart](images/payment_method_distribution.png)


#### Monthly revenue trend:

📸 Code Used:

![Task 6 Subcode3](images/task6_subcode3.png)

📸 Graph Screenshot:

![Monthly Revenue Trends](images/monthly_revenue_trends.png)


#### Revenue by season and customer category:

📸 Code Used:

![Task 6 Subcode4](images/task6_subcode4.png)

📸 Graph Screenshot:

![Seasonal Heatmap](images/heatmap_revenue_season_customer.png)

---

## 5. Results & Insights

After running the analysis and reviewing the outputs and visualizations, I observed a few clear patterns in the data. These results help in understanding how different customers behaved, how promotions worked, and how the business performed across locations and seasons.

---

###  Monthly Revenue Trends

- Years **2020–2023** follow a similar pattern  
- Dip in Feb → rise till April → small drop mid-year → increase toward November  
- 2024 suddenly drops to **0 after May**, so that year’s data looks incomplete or missing  

📌 *Revenue patterns for the business remain stable across multiple years, indicating predictable seasonal demand. The strong months can be targeted for promotions and stocking strategies. The sudden drop in 2024 is not a trend — it is likely incomplete or corrupted data and needs correction before using 2024 year in forecasting.*

---

###  Payment Method Distribution

- All payment methods are used almost equally  
- No single method dominates  

📌 *Since all payment methods are used equally, the business should continue offering multiple payment options rather than prioritizing one system.*

---

###  Avg Spending per Season

- Differences are very small  
- Summer slightly highest, Spring slightly lowest  

📌 *Customer spending seems steady — doesn't change much based on season.The business does not rely on seasonal spikes and should instead focus on increasing transaction volume rather than basket value*

---

###  Heatmap — Revenue by Customer Category

- Senior Citizens, Middle-Aged customers, and Professionals contribute most revenue  
- Students and Young Adults spend the least  

📌 *The business relies heavily on Professionals, Middle-Aged customers, and Senior Citizens. These groups should receive more targeted promotions, loyalty programs, and bundled offers. Students and Young Adults may require personalized marketing, student discounts, or product repositioning to increase engagement.*

---

###  Summary of Observations

✔ Revenue trends are consistent across 2020–2023, indicating a stable and predictable customer base
✔ Slight revenue peak during March–April and September–November, hinting at seasonal shopping cycles  
✔ Missing data in 2024 needs correction  
✔ All payment options are equally used
✔ Average spending per transaction remains stable across seasons, suggesting purchases are mostly routine rather than seasonal
✔ A few customer segments generate most revenue  

---

## 6. Conclusion

Overall, the dataset shows steady purchasing behavior with a few clear high-value customer groups. Seasonal trends are visible in volume but not in how much customers spend. With targeted promotions and cleaning the missing data from 2024, this dataset can support stronger decision-making.

---

## 7. Reflection & Learnings

Since I’m still learning Python and Data Analysis, this project helped me practice working with real-world-style data - especially cleaning it, understanding structure, and choosing the right visual to explain a trend, while the practice assignments in vocareum lab - lied the foundation. Running everything step-by-step also helped me understand why each part was written and not just run it blindly.

---

<div style="page-break-after: always;"></div>
