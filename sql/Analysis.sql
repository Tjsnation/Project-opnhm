-- RetailPulse Analysis - 500 sales, Jan 2026

-- 1. Best Store
SELECT s.StoreName, SUM(f.SalesAmount) as TotalSales
FROM FactSales f
JOIN DimStore s ON f.StoreKey = s.StoreKey
GROUP BY s.StoreName
ORDER BY TotalSales DESC;

-- 2. Best Product Overall
SELECT p.ProductName, SUM(f.SalesAmount) as TotalSales
FROM FactSales f
JOIN DimProduct p ON f.ProductKey = p.ProductKey
GROUP BY p.ProductName
ORDER BY TotalSales DESC;

-- 3. Monthly Total
SELECT YEAR(f.SaleDate) as Year, MONTH(f.SaleDate) as Month, SUM(f.SalesAmount) as TotalSales
FROM FactSales f
GROUP BY YEAR(f.SaleDate), MONTH(f.SaleDate)
ORDER BY Year, Month;

-- 4. Top 5 Best Days
SELECT f.SaleDate, SUM(f.SalesAmount) as TotalSales
FROM FactSales f
GROUP BY f.SaleDate
ORDER BY TotalSales DESC
LIMIT 5;

-- 5. Best Product in Nagpur
SELECT p.ProductName, SUM(f.SalesAmount) as TotalSales
FROM FactSales f
JOIN DimStore s ON f.StoreKey = s.StoreKey
JOIN DimProduct p ON f.ProductKey = p.ProductKey
WHERE s.StoreName = 'Nagpur'
GROUP BY p.ProductName
ORDER BY TotalSales DESC;