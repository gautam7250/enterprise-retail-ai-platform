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




