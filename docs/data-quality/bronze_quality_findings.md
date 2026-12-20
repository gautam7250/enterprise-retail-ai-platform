# Bronze Data Quality Finding: Future-Dated Returns

**Dataset:** bronze_returns

**Total records:** 730

**Affected records:** 12

**Issue:** Return dates occurring after the ingestion date.

**Root cause:** The synthetic data generator permits return dates up to 30 days after the associated order date without enforcing an upper boundary based on the ingestion date.

**Impact:** Future-dated returns may distort return-rate, refund, and revenue reporting.

**Resolution:**
1. Preserve all original records in Bronze.
2. Identify records where `return_date` is greater than the ingestion date.
3. Quarantine the 12 affected records.
4. Exclude quarantined records from trusted Silver transformations until investigated.
5. Correct the synthetic generator in a future dataset refresh.

**Status:** Identified; quarantine implementation pending.



# RETAILNOVA — Data Quality & Reliability Framework

## 1. Objective

The objective of the data quality framework is to ensure that analytical datasets are accurate, consistent, complete and reliable before reaching the Gold layer and Power BI semantic model.

## 2. Data Quality Dimensions

| Dimension | Description |
|---|---|
| Completeness | Required fields should not be missing |
| Uniqueness | Dimension keys should be unique |
| Validity | Values must follow expected business rules |
| Referential Integrity | Fact foreign keys should match dimension keys |
| Consistency | Related fields should follow consistent business logic |
| Accuracy | Business calculations should produce valid results |

## 3. Validation Scope

### Bronze Layer
- Inspect incoming schema and record counts.
- Identify missing or malformed values.
- Preserve source data for traceability.

### Silver Layer
- Standardise data types and formats.
- Apply cleansing and transformation rules.
- Validate business-critical fields.
- Identify duplicate and invalid records.

### Gold Layer
- Validate dimension key uniqueness.
- Validate fact-to-dimension relationships.
- Check required fields and business constraints.
- Reconcile aggregate values where applicable.

## 4. Gold Layer Validation Results

The following Gold tables were successfully validated:

| Table | Validated rows |
|---|---:|
| dim_customer | 5,000 |
| dim_product | 500 |
| dim_date | 719 |
| fact_sales | 25,000 |
| fact_returns | 718 |
| fact_inventory | 2,500 |
| Total | 34,437 |

## 5. Validation Execution

Gold-layer data quality validation jobs were executed successfully.

The project includes validation results recorded during the engineering workflow.

## 6. Reliability Improvements

Potential production enhancements:

- Automated pipeline failure alerts.
- Retry policies for transient failures.
- Data freshness monitoring.
- Validation thresholds and failure gates.
- Historical validation result tracking.
- Pipeline execution logging.
- Recovery and replay procedures.

## 7. Future Enhancements

- Implement automated data quality regression tests.
- Add pipeline-level monitoring and alerting.
- Track rejected records and validation failure reasons.
- Add end-to-end reconciliation between source and Gold datasets.
- Implement SLA monitoring for data availability.


