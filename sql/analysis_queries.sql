USE GazaProjectDB;

-- =====================================================
-- Gaza Project – Analysis Queries (Shahd)
-- Chapters: 1. Population | 4. Daily Life | 5. Displacement
-- =====================================================

-- Q1. Population growth by governorate (2016 → 2026)
SELECT g.Governorate,
       g.Region,
       MAX(CASE WHEN p.Year = 2016 THEN p.Population END) AS Pop_2016,
       MAX(CASE WHEN p.Year = 2026 THEN p.Population END) AS Pop_2026,
       CAST(100.0 * (MAX(CASE WHEN p.Year = 2026 THEN p.Population END)
                   - MAX(CASE WHEN p.Year = 2016 THEN p.Population END))
                   / MAX(CASE WHEN p.Year = 2016 THEN p.Population END) AS DECIMAL(5,1)) AS Growth_Pct
FROM fact_population p
JOIN dim_governorate g ON p.Pcode = g.Pcode
GROUP BY g.Governorate, g.Region
ORDER BY Growth_Pct DESC;


-- Q2. Which food category was hit hardest? (peak price vs pre-crisis, by region)
WITH base AS (
    SELECT Region, category, commodity,
           AVG(price_per_unit) AS pre_price
    FROM fact_food_prices
    WHERE [date] >= '2022-01-01' AND [date] < '2023-10-01'
    GROUP BY Region, category, commodity
),
peak AS (
    SELECT Region, commodity,
           MAX(price_per_unit) AS peak_price
    FROM fact_food_prices
    WHERE [date] >= '2023-10-01'
    GROUP BY Region, commodity
)
SELECT b.category,
       CAST(AVG(CASE WHEN b.Region = 'Gaza Strip' THEN p.peak_price / b.pre_price END) AS DECIMAL(6,1)) AS Gaza_Times,
       CAST(AVG(CASE WHEN b.Region = 'West Bank'  THEN p.peak_price / b.pre_price END) AS DECIMAL(6,1)) AS WestBank_Times,
       COUNT(DISTINCT b.commodity) AS Items
FROM base b
JOIN peak p ON b.Region = p.Region AND b.commodity = p.commodity
WHERE b.pre_price > 0
GROUP BY b.category
ORDER BY Gaza_Times DESC;


-- Q3. Displacement as a share of the population
WITH pop AS (
    SELECT p.[Year],
           SUM(p.Population) AS Total_Pop,
           SUM(CASE WHEN g.Region = 'Gaza Strip' THEN p.Population END) AS Gaza_Pop
    FROM fact_population p
    JOIN dim_governorate g ON p.Pcode = g.Pcode
    GROUP BY p.[Year]
)
SELECT d.[Year],
       d.New_Displacements,
       d.IDPs_End_of_Year,
       pop.Total_Pop,
       CAST(100.0 * d.IDPs_End_of_Year / pop.Total_Pop AS DECIMAL(5,1)) AS IDPs_Pct_of_Population,
       CAST(1.0 * d.New_Displacements / pop.Gaza_Pop AS DECIMAL(5,2))    AS Moves_per_Gaza_Resident
FROM fact_displacement_annual d
JOIN pop ON d.[Year] = pop.[Year]
ORDER BY d.[Year];