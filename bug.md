# QA-01 | Order 102 has two full captures
**Training fixture · High severity · Data discrepancy**

1. Load the sample data with `sqlite3 :memory: < payments.sql`.
2. Inspect row 102 and compare it with the single-capture control 101.
3. Check payment IDs 2 and 3 in the input.

**Expected:** One capture of 1,500 cents for order 102. Zero balance difference.

**Observed:** Two captures of 1,500 cents each. Net exceeds the order total by 1,500 cents.

**Impact:** Potential duplicate charge. The dataset demonstrates the discrepancy but does not establish a cause. Check request IDs and retry logs before attributing it to a double tap.

**Retest:** Repeat C04 and C05. Confirm one capture and zero difference. A declined order such as 103 should be investigated separately from duplicate charges.
