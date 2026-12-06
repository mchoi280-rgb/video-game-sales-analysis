# Video Game Sales Performance Analysis

## Project Overview

I created this project to better understand the video game industry through historical sales data. I wanted to explore what makes certain games, publishers, genres, and consoles more successful than others, while also examining how sales differ across geographic markets.

Throughout this project, I used Python to clean and prepare the data, SQL to answer business-related questions, and Tableau to create an interactive dashboard that presents my findings.

## Dashboard Preview
![Video Game Sales Dashboard](Video%20Game%20Sales%20Overview.png)
  [View Interactive Tableau Dashboard]
  
(https://public.tableau.com/app/profile/matthew.choi1849/viz/VideoGameSalesDashboard_17965204082730/VideoGameSalesOverview)


## Tools & Technologies

- **Excel** – Initial data exploration
- **Python (Pandas)** – Data cleaning and preparation
- **SQL** – Data analysis and querying
- **SQLite** – Database creation and management
- **Tableau** – Data visualization and interactive dashboard
- **GitHub** – Project documentation and version control

## Dataset Overview

| Metric | Result |
|---|---:|
| Original Records | 64,016 |
| Cleaned Records | 63,998 |
| Duplicate Records Removed | 18 |
| Records with Reported Sales | 18,919 |
| Total Reported Global Sales | 6.61 Billion Copies |

## Data Cleaning

Before starting the analysis, I explored the original dataset to identify missing values, duplicate records, and inconsistent formatting.

Using Python and Pandas, I:

- Removed unnecessary columns and duplicate records.
- Cleaned and standardized text fields.
- Converted release dates into a consistent format.
- Created a release year column for historical analysis.
- Separated records with reported sales from the complete cleaned dataset.
- Imported both datasets into a SQLite database.

I chose not to replace missing sales values with zero because missing information does not necessarily mean that a game had no sales.

## SQL Analysis

After cleaning the data, I wrote SQL queries to explore several business questions:

- Which video games have the highest reported sales?
- Which publishers and consoles perform the best?
- What are the most successful video game genres?
- How do sales differ across geographic regions?
- How do reported sales vary by release year?
- Which genres receive the highest average critic scores?
- What percentage of reported global sales does each publisher account for?

Throughout the analysis, I used SQL concepts such as aggregate functions, GROUP BY, ORDER BY, WHERE, HAVING, and window functions.

## Tableau Dashboard

I created an interactive Tableau dashboard to make the results easier to understand and explore.

The dashboard includes:

- Total reported global sales
- Top 10 publishers
- Sales by genre
- Sales by release year
- Regional sales comparison
- Top 10 gaming consoles
- Relationship between critic scores and sales

Users can select different genres to filter the dashboard and explore how sales performance changes across the visualizations.

## Key Findings

### Publisher Performance

Activision had the highest reported sales among individual publisher labels, with approximately 722.8 million copies sold. The top 10 publisher labels accounted for approximately 56.7% of reported global sales.

### Genre Performance

Sports was the highest-selling genre, followed by Action and Shooter. Together, these three genres accounted for approximately 50% of reported global sales.

### Regional Sales

North America was the largest recorded market, accounting for approximately 50.7% of reported regional sales. Europe and Africa followed with approximately 29%.

### Console Performance

PlayStation 2 had the highest reported game sales at approximately 1.03 billion copies, followed by Xbox 360 and PlayStation 3.

### Critic Scores and Sales

The scatter plot showed a positive relationship between critic scores and reported sales. However, many highly rated games still had relatively low sales, suggesting that critic scores alone are not enough to predict commercial success.

## Business Recommendations

Based on my findings, video game publishers could use historical genre performance and regional sales patterns to help guide product development and marketing decisions.

However, other factors such as pricing, competition, marketing budgets, and consumer preferences should also be considered. Historical sales performance can provide useful context, but it does not guarantee future success.

## Data Limitations

One of the biggest challenges in this project was the amount of missing data. Approximately 70.4% of the cleaned records did not contain global sales figures.

Because of this, the findings represent available reported sales rather than the entire video game industry.

Additionally:

- Sales are measured in copies sold, not revenue or profit.
- Sales by release year represent reported lifetime sales grouped by when games were released.
- Related publisher names, such as Electronic Arts and EA Sports, are treated separately as recorded in the dataset.
- The relationship between critic scores and sales does not establish causation.

## What I Learned

This project helped me gain hands-on experience with the data analytics process, from working with raw data to communicating findings through visualizations.

It also helped me understand the importance of checking data quality, validating results across different tools, and recognizing the limitations of a dataset before drawing conclusions.

## Data Source
- Dataset: VGChartz Video Game Sales (2024)
- Provider: Maven Analytics Data Playground
- Original Source: Kaggle (ASANICZKA)
- Listed License: ODC-BY
- [Download Dataset](https://mavenanalytics.io/data-playground/video-game-sales)
  
## How to Run This Project

1. Clone this repository.
2. Download the original video game sales dataset.
3. Create a folder named `data` in the project directory.
4. Place `vgchartz-2024.csv` inside the data folder.
5. Install the required Python library:

  python -m pip install -r requirements.txt
  
6. Explore and clean the dataset:

       python python/data_exploration.py
       python python/data_cleaning.py

7. Create the SQLite database:

       python python/create_database.py

8. Run the SQL analysis:

       sqlite3 -header -column data/video_game_sales.db < sql/sales_analysis.sql

9. Review the dashboard preview in this repository.
VGChartz Video Game Sales Dataset (2024)

## Author

**Matthew Choi**

University of Maryland, College Park
