-- SQLite. Prices represented in integer cents to avoid floating-point grouping.
-- Q1 public snapshot title-row coverage (not official catalog coverage).
SELECT count(*) AS sample_rows, count(review_count) AS observed_review_counts,
       count(rating) AS observed_ratings,
       sum(CASE WHEN price_cents=0 THEN 1 ELSE 0 END) AS displayed_free,
       sum(CASE WHEN price_cents>0 THEN 1 ELSE 0 END) AS displayed_paid
FROM title_sample;

-- Q2 displayed price tiers within the selected sample only.
SELECT price_cents, count(*) AS displayed_rows
FROM title_sample GROUP BY price_cents ORDER BY price_cents;

-- Q3 ordered endpoints; Python computes descriptive median using the ordered sample.
SELECT price_cents FROM title_sample ORDER BY price_cents;

-- Q4 first-party-vs-third-party distinction: these are tracker-reported values.
SELECT metric,value,unit FROM catalog_snapshot ORDER BY metric;

-- Q5 category labels overlap: list separately, never sum.
SELECT category_label,reported_count FROM category_snapshot
ORDER BY reported_count DESC,category_label;
