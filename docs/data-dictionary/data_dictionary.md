# RetailNova – Source Data Dictionary

**Version:** 1.0  
**Layer:** Source / Raw  
**Format:** CSV  
**Date:** December 2026

## 1. Customers

| Column | Data Type | Description | Nullable |
|---|---|---|---|
| customer_id | STRING | Unique customer identifier (PK) | No |
| first_name | STRING | Customer first name | No |
| last_name | STRING | Customer last name | No |
| email | STRING | Customer email | No |
| city | STRING | Customer city | Yes |
| country | STRING | Customer country | No |
| customer_segment | STRING | Customer classification | Yes |
| registration_date | DATE | Registration date | No |
| created_at | TIMESTAMP | Record creation timestamp | No |
| updated_at | TIMESTAMP | Last modification timestamp | No |

## 2. Products

| Column | Data Type | Description | Nullable |
|---|---|---|---|
| product_id | STRING | Unique product identifier (PK) | No |
| product_name | STRING | Product name | No |
| category | STRING | Product category | No |
| brand | STRING | Product brand | Yes |
| unit_price | DECIMAL(12,2) | Selling price | No |
| unit_cost | DECIMAL(12,2) | Product cost | No |
| is_active | BOOLEAN | Product availability status | No |
| created_at | TIMESTAMP | Record creation timestamp | No |
| updated_at | TIMESTAMP | Last modification timestamp | No |

## 3. Orders

| Column | Data Type | Description | Nullable |
|---|---|---|---|
| order_id | STRING | Unique order identifier (PK) | No |
| customer_id | STRING | Customer reference (FK) | No |
| order_date | DATE | Order creation date | No |
| order_status | STRING | Order processing status | No |
| payment_method | STRING | Payment method | No |
| sales_channel | STRING | Sales channel | No |
| shipping_country | STRING | Shipping destination | No |
| order_total | DECIMAL(14,2) | Order total after discounts | No |
| created_at | TIMESTAMP | Record creation timestamp | No |
| updated_at | TIMESTAMP | Last modification timestamp | No |

## 4. Order Items

| Column | Data Type | Description | Nullable |
|---|---|---|---|
| order_item_id | STRING | Unique order item identifier (PK) | No |
| order_id | STRING | Order reference (FK) | No |
| product_id | STRING | Product reference (FK) | No |
| quantity | INTEGER | Purchased quantity | No |
| unit_price | DECIMAL(12,2) | Selling price per unit | No |
| unit_cost | DECIMAL(12,2) | Cost per unit | No |
| discount_amount | DECIMAL(12,2) | Discount applied | No |
| line_total | DECIMAL(14,2) | Net line amount | No |
| created_at | TIMESTAMP | Record creation timestamp | No |
| updated_at | TIMESTAMP | Last modification timestamp | No |

## 5. Inventory

| Column | Data Type | Description | Nullable |
|---|---|---|---|
| inventory_id | STRING | Unique inventory record (PK) | No |
| product_id | STRING | Product reference (FK) | No |
| warehouse_id | STRING | Warehouse identifier | No |
| stock_quantity | INTEGER | Available stock quantity | No |
| reorder_level | INTEGER | Minimum stock threshold | No |
| snapshot_date | DATE | Inventory snapshot date | No |
| updated_at | TIMESTAMP | Last modification timestamp | No |

## 6. Returns

| Column | Data Type | Description | Nullable |
|---|---|---|---|
| return_id | STRING | Unique return identifier (PK) | No |
| order_id | STRING | Original order reference (FK) | No |
| product_id | STRING | Returned product reference (FK) | No |
| return_date | DATE | Date of return | No |
| return_quantity | INTEGER | Returned quantity | No |
| return_reason | STRING | Reason for return | Yes |
| refund_amount | DECIMAL(12,2) | Refund amount | No |
| created_at | TIMESTAMP | Record creation timestamp | No |
| updated_at | TIMESTAMP | Last modification timestamp | No |

## 7. Relationships

- Customers (1) → (Many) Orders
- Orders (1) → (Many) Order Items
- Products (1) → (Many) Order Items
- Products (1) → (Many) Inventory Records
- Orders (1) → (Many) Returns
- Products (1) → (Many) Returns

## 8. Data Engineering Rules

1. Primary keys must be unique and non-null.
2. Foreign keys must reference existing parent records.
3. Monetary amounts must be non-negative.
4. Quantities must be positive for order and return records.
5. Timestamps must follow a consistent UTC convention in the platform.
6. Source records must retain their original values in Bronze.
7. Invalid records must be logged and handled according to the agreed data-quality policy.

## 9. Incremental Loading Strategy

- `created_at`: identifies record creation.
- `updated_at`: identifies record modifications.
- Watermark: tracks the last successfully processed source timestamp.
- Duplicate prevention: use business keys and deterministic merge logic.


# RETAILNOVA — Dimensional Data Model

## Overview
RetailNova uses a star-schema-oriented semantic model.

## Dimension Tables

| Table | Rows | Purpose |
|---|---:|---|
| dim_customer | 5,000 | Customer analysis |
| dim_product | 500 | Product and category analysis |
| dim_date | 719 | Time-based analysis |

## Fact Tables

| Table | Rows | Purpose |
|---|---:|---|
| fact_sales | 25,000 | Sales transactions |
| fact_returns | 718 | Product returns |
| fact_inventory | 2,500 | Inventory snapshots |

## Relationships

All eight relationships are active, one-to-many, with single-direction filtering.

- dim_customer → fact_sales
- dim_customer → fact_returns
- dim_product → fact_sales
- dim_product → fact_returns
- dim_product → fact_inventory
- dim_date → fact_sales
- dim_date → fact_returns
- dim_date → fact_inventory

## Modelling Benefits

- Consistent dimensional filtering.
- Easier DAX measure development.
- Improved analytical usability.
- Reusable dimensions across business processes.
- Clear separation between facts and descriptive attributes.



# RETAILNOVA — Gold Layer Data Dictionary

## 1. Overview

This document describes the Gold-layer analytical tables used by the RetailNova semantic model.

Total Gold records: 34,437.

## 2. Dimension Tables

### dim_customer

| Attribute | Description |
|---|---|
| customer_id | Unique customer identifier |
| Purpose | Customer segmentation and sales analysis |
| Row count | 5,000 |
| Table type | Dimension |

### dim_product

| Attribute | Description |
|---|---|
| product_id | Unique product identifier |
| category | Product category |
| Purpose | Product and category performance analysis |
| Row count | 500 |
| Table type | Dimension |

### dim_date

| Attribute | Description |
|---|---|
| date_key | Date dimension key |
| date | Calendar date |
| year | Calendar year |
| month | Numeric month |
| month_name | Month name |
| Purpose | Time-based analysis |
| Row count | 719 |
| Table type | Dimension |

## 3. Fact Tables

### fact_sales

| Attribute | Description |
|---|---|
| order_id | Order identifier |
| customer_id | Customer foreign key |
| product_id | Product foreign key |
| date_key | Date foreign key |
| line_total | Sales line revenue |
| quantity | Units sold |
| gross_amount | Gross sales amount |
| cost_amount | Product cost |
| discount_amount | Discount amount |
| Purpose | Retail sales and profitability analysis |
| Row count | 25,000 |

### fact_returns

| Attribute | Description |
|---|---|
| return_id | Return identifier |
| customer_id | Customer foreign key |
| product_id | Product foreign key |
| date_key | Date foreign key |
| return_quantity | Units returned |
| refund_amount | Refund value |
| Purpose | Returns and refund analysis |
| Row count | 718 |

### fact_inventory

| Attribute | Description |
|---|---|
| product_id | Product foreign key |
| date_key | Date foreign key |
| Purpose | Inventory availability and stock analysis |
| Row count | 2,500 |

## 4. Data Modelling Notes

- Dimension tables provide descriptive attributes.
- Fact tables contain measurable business events or snapshots.
- Foreign keys connect facts to shared dimensions.
- Relationships use one-to-many cardinality and single-direction filtering.

## 5. Important Note

This is a high-level business dictionary. Confirm exact column names, data types, nullability and key constraints against the actual Gold tables before treating this document as a complete technical schema.
