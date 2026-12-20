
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


## RETAILNOVA Architecture

```mermaid
flowchart TD
    A["Source Data<br/>Customers · Products<br/>Orders · Inventory · Returns"]

    subgraph FABRIC["Microsoft Fabric"]
        subgraph BRONZE["Bronze Layer — Raw"]
            B["Bronze Delta Tables<br/>6 source tables"]
        end

        subgraph SILVER["Silver Layer — Cleansed"]
            C["Data Cleaning<br/>Standardisation<br/>Deduplication"]
        end

        subgraph GOLD["Gold Layer — Business Ready"]
            D["dim_customer"]
            E["dim_product"]
            F["dim_date"]
            G["fact_sales"]
            H["fact_returns"]
            I["fact_inventory"]
        end

        J["Data Quality Validation"]
        K["Power BI Semantic Model<br/>Star Schema · 8 Relationships"]
    end

    L["Power BI<br/>RetailNova Dashboard"]

    A --> B
    B --> C
    C --> D
    C --> E
    C --> F
    C --> G
    C --> H
    C --> I

    D --> J
    E --> J
    F --> J
    G --> J
    H --> J
    I --> J

    J --> K
    K --> L

    classDef source fill:#E8EAF6,stroke:#5965A8,color:#20264D
    classDef bronze fill:#F5E7D7,stroke:#B87936,color:#513719
    classDef silver fill:#DCEBE4,stroke:#54816C,color:#183B35
    classDef gold fill:#F3DFE1,stroke:#B66B78,color:#542C35
    classDef bi fill:#E5E8F4,stroke:#5965A8,color:#20264D

    class A source
    class B bronze
    class C silver
    class D,E,F,G,H,I gold
    class J,K,L bi
```

### Architecture highlights

- **Bronze:** Six raw source tables stored in Delta format.
- **Silver:** Cleansing and standardisation before analytical modelling.
- **Gold:** Three dimensions and three fact tables.
- **Quality:** Validation checks across the Gold layer.
- **Semantic model:** Eight active relationships.
- **Analytics:** Power BI dashboard for retail business intelligence.

# RETAILNOVA — Enterprise Architecture

```mermaid
flowchart TB
    A["Retail Source Data<br/>Customers • Products • Orders<br/>Order Items • Inventory • Returns"]

    subgraph FABRIC["Microsoft Fabric — Lakehouse Platform"]
        B["BRONZE LAYER<br/>Raw Delta Tables"]
        C["SILVER LAYER<br/>Cleansing • Standardisation<br/>Validation • Transformation"]
        D["GOLD LAYER<br/>dim_customer • dim_product<br/>dim_date<br/>fact_sales • fact_returns<br/>fact_inventory"]

        B --> C
        C --> D
    end

    subgraph ANALYTICS["Analytics & Consumption"]
        E["Power BI Semantic Model<br/>Star Schema • DAX Measures"]
        F["RETAILNOVA Dashboard<br/>Revenue • Profit • Sales<br/>Returns • Inventory • KPIs"]
        E --> F
    end

    G["Data Quality Framework<br/>Completeness • Uniqueness<br/>Validity • Referential Integrity"]

    A --> B
    D --> E
    C --> G
    D --> G

    style A fill:#183B35,color:#fff
    style B fill:#DCEBE4,color:#183B35
    style C fill:#E5E8F4,color:#25352F
    style D fill:#F5E7D7,color:#25352F
    style E fill:#DCEBE4,color:#183B35
    style F fill:#183B35,color:#fff
    style G fill:#F3DFE1,color:#25352F
```


