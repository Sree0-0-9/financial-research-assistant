-- Run once in an empty demonstration schema. No existing table is replaced.
CREATE TABLE research_facts (doc_id VARCHAR, issuer VARCHAR, fy INTEGER, metric VARCHAR, amount NUMBER(12,0))
AS SELECT * FROM VALUES
('K01', 'Koru Parcel', 2025, 'Revenue', 12000),
('K02', 'Koru Parcel', 2025, 'Cost', 8400),
('K03', 'Koru Parcel', 2026, 'Revenue', 13800),
('K04', 'Koru Parcel', 2026, 'Cost', 10350),
('T01', 'Tide Timber', 2025, 'Revenue', 9500),
('T02', 'Tide Timber', 2025, 'Cost', 7030),
('T03', 'Tide Timber', 2026, 'Revenue', 9800),
('T04', 'Tide Timber', 2026, 'Cost', 6958);

SELECT issuer, fy, metric, COUNT(*) AS rows_per_key
FROM research_facts
GROUP BY issuer,fy,metric HAVING COUNT(*) <> 1;
