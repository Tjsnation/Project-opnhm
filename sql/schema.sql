USE retailpulse;

CREATE TABLE DimStore (
  StoreKey INT AUTO_INCREMENT PRIMARY KEY,
  StoreCode VARCHAR(20) UNIQUE,
  StoreName VARCHAR(100),
  City VARCHAR(50),
  Region VARCHAR(50)
);

CREATE TABLE DimProduct (
  ProductKey INT AUTO_INCREMENT PRIMARY KEY,
  SKU VARCHAR(20) UNIQUE,
  ProductName VARCHAR(100),
  Category VARCHAR(50)
);

CREATE TABLE FactSales (
  SalesKey INT AUTO_INCREMENT PRIMARY KEY,
  StoreKey INT,
  ProductKey INT,
  BillNo VARCHAR(20),
  SaleDate DATE,
  Quantity INT,
  SalesAmount DECIMAL(10,2),
  FOREIGN KEY (StoreKey) REFERENCES DimStore(StoreKey),
  FOREIGN KEY (ProductKey) REFERENCES DimProduct(ProductKey)
);