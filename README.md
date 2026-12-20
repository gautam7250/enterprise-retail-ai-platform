
# RETAILNOVA | Enterprise Retail Intelligence Platform

### From Raw Retail Data to Business Intelligence with Microsoft Fabric

[![Microsoft Fabric](https://img.shields.io/badge/Microsoft%20Fabric-Data%20Engineering-blue)]
[![PySpark](https://img.shields.io/badge/PySpark-Transformations-orange)]
[![Delta Lake](https://img.shields.io/badge/Delta%20Lake-Lakehouse-purple)]
[![Power BI](https://img.shields.io/badge/Power%20BI-Analytics-yellow)]
[![Python](https://img.shields.io/badge/Python-Engineering-blue)]
[![SQL](https://img.shields.io/badge/SQL-Data%20Modelling-lightgrey)]

---

## Project Overview

RETAILNOVA is an end-to-end retail analytics platform designed to transform raw retail datasets into trusted, business-ready insights.

The solution uses Microsoft Fabric, PySpark, Delta Lake and Power BI to implement a medallion architecture, dimensional modelling, data quality validation and interactive business intelligence.

## Architecture

```text
Retail Data Sources
        |
        v
Microsoft Fabric
        |
        v
Bronze Layer
Raw Data Ingestion
        |
        v
Silver Layer
Cleansing and Transformation
        |
        v
Gold Layer
Dimensional Data Model
        |
        v
Power BI Semantic Model
        |
        v
RETAILNOVA Dashboard
Business Intelligence
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Microsoft Fabric | Data platform |
| PySpark | Data transformations |
| Delta Lake | Lakehouse storage |
| SQL | Data analysis and modelling |
| Power BI | Business intelligence |
| DAX | Analytical measures |
| Git / GitHub | Version control |

## Gold Layer

| Table | Rows | Type |
|---|---:|---|
| dim_customer | 5,000 | Dimension |
| dim_product | 500 | Dimension |
| dim_date | 719 | Dimension |
| fact_sales | 25,000 | Fact |
| fact_returns | 718 | Fact |
| fact_inventory | 2,500 | Fact |
| **Total** | **34,437** | |

## Data Engineering Capabilities

- Medallion architecture implementation.
- PySpark-based data transformations.
- Delta Lake analytical tables.
- Dimensional data modelling.
- Star-schema semantic model.
- Data quality validation.
- Business metric development using DAX.

## Business Intelligence

The Power BI dashboard analyses:

- Revenue and profitability.
- Sales and order performance.
- Product category performance.
- Customer insights.
- Inventory performance.
- Returns and refunds.

## Documentation

Detailed project documentation:

- [Enterprise Architecture](docs/architecture.md)
- [Dimensional Data Model](docs/data-model.md)
- [Data Dictionary](docs/data-dictionary.md)
- [Data Quality Framework](docs/data-quality-framework.md)
- [CI/CD and Deployment Strategy](docs/cicd-deployment.md)

## Project Status

**Core analytics platform completed.**

- [x] Bronze, Silver and Gold data layers.
- [x] Gold-layer validation.
- [x] Star-schema semantic model.
- [x] DAX measures.
- [x] Power BI dashboard.
- [x] Technical documentation.


## Enterprise Architecture

The RETAILNOVA platform follows a Microsoft Fabric Medallion Architecture, transforming raw retail data into trusted business intelligence.

![RETAILNOVA Enterprise Architecture](docs/architecture-diagram.md)

**Architecture layers:**
- **Bronze:** Raw source data ingestion.
- **Silver:** Data cleansing, standardisation and validation.
- **Gold:** Business-ready dimensional models and fact tables.
- **Semantic Model:** Star schema with DAX measures.
- **Power BI:** Interactive retail intelligence dashboards.


## Author

**Gautam Sharma**

Data Engineering | Microsoft Fabric | Azure | PySpark | Databricks | Power BI

---

This project is developed as a hands-on enterprise-style data engineering and business intelligence portfolio project.
