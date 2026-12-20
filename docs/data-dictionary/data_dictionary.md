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
