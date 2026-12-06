-- Video Game Sales Analysis
-- All sales figures are measured in millions of copies.

-- 1. Overall sales performance
SELECT
    COUNT(*) AS total_records,
    ROUND(SUM(total_sales), 2) AS global_sales,
    ROUND(AVG(total_sales), 2) AS average_sales
FROM sales;


-- 2. Top 10 bestselling games across platforms
SELECT
    title,
    ROUND(SUM(total_sales), 2) AS global_sales
FROM sales
GROUP BY title
ORDER BY global_sales DESC
LIMIT 10;


-- 3. Top 10 publishers by global sales
SELECT
    publisher,
    ROUND(SUM(total_sales), 2) AS global_sales
FROM sales
GROUP BY publisher
ORDER BY global_sales DESC
LIMIT 10;


-- 4. Sales performance by genre
SELECT
    genre,
    COUNT(*) AS game_records,
    ROUND(SUM(total_sales), 2) AS global_sales
FROM sales
GROUP BY genre
ORDER BY global_sales DESC;


-- 5. Top 10 consoles by global sales
SELECT
    console,
    ROUND(SUM(total_sales), 2) AS global_sales
FROM sales
GROUP BY console
ORDER BY global_sales DESC
LIMIT 10;


-- 6. Regional sales by genre
SELECT
    genre,
    ROUND(SUM(na_sales), 2) AS north_america,
    ROUND(SUM(jp_sales), 2) AS japan,
    ROUND(SUM(pal_sales), 2) AS europe_africa,
    ROUND(SUM(other_sales), 2) AS other_regions
FROM sales
GROUP BY genre
ORDER BY SUM(total_sales) DESC;


-- 7. Recorded sales by game release year
SELECT
    release_year,
    ROUND(SUM(total_sales), 2) AS global_sales
FROM sales
WHERE release_year IS NOT NULL
GROUP BY release_year
ORDER BY release_year;


-- 8. Average critic score by genre
SELECT
    genre,
    COUNT(critic_score) AS rated_records,
    ROUND(AVG(critic_score), 2) AS average_score
FROM games
WHERE critic_score IS NOT NULL
GROUP BY genre
HAVING COUNT(critic_score) >= 30
ORDER BY average_score DESC;


-- 9. Publisher share of reported global sales
SELECT
    publisher,
    ROUND(SUM(total_sales), 2) AS global_sales,
    ROUND(
        100.0 * SUM(total_sales) /
        SUM(SUM(total_sales)) OVER (), 2
    ) AS market_share_pct
FROM sales
GROUP BY publisher
ORDER BY global_sales DESC
LIMIT 10;
