
# RETAILNOVA — Enterprise Architecture

## 1. Overview

RetailNova is an end-to-end retail analytics platform built using Microsoft Fabric, PySpark, Delta Lake and Power BI.

The platform transforms raw retail data into trusted analytical datasets and business intelligence.

## 2. Architecture Layers

### Bronze — Raw Data
Stores ingested source datasets with minimal transformation.

### Silver — Cleansed Data
Applies data cleansing, standardisation, validation and transformation.

### Gold — Business-Ready Data
Provides dimensional models optimised for analytical workloads.

### Semantic Model
Connects dimension and fact tables through a star schema and exposes business measures using DAX.

### Power BI
Provides interactive retail performance reporting and business insights.

## 3. Gold Data Model

### Dimension Tables
- dim_customer — 5,000 rows
- dim_product — 500 rows
- dim_date — 719 rows

### Fact Tables
- fact_sales — 25,000 rows
- fact_returns — 718 rows
- fact_inventory — 2,500 rows

Total validated Gold records: 34,437.

## 4. Business Intelligence

The reporting layer analyses:
- Revenue and profitability
- Orders and sales performance
- Product category performance
- Customer behaviour
- Inventory health
- Returns and refunds

## 5. Technology Stack

- Microsoft Fabric
- PySpark
- Delta Lake
- SQL
- Power BI
- DAX
- Git and GitHub

## 6. Data Quality

Gold-layer validation checks were executed successfully.

The final analytical datasets were checked for data quality before being used in the semantic model.
