# Data dictionary

## public_title_sample.csv
- `sample_id`: locally assigned row identifier, not an ASIN or product identifier.
- `title_label`: shortened displayed title label; no global identity or uniqueness implied.
- `price_usd`: displayed snapshot price in USD, stored as a nonnegative decimal. Zero means a displayed free price, not zero sales.
- `displayed_month`: displayed month abbreviation; more precise date/year is not inferred.
- `review_count`: review count where displayed; blank means missing, not zero.
- `rating_out_of_5`: displayed rating when reported; blank means missing, not zero.
- `snapshot_date`: historical observation date (2026-12-23).
- `source_id`: foreign key to public source description.

## public_catalog_snapshot.csv
Each row is a tracker-reported metric, unit, historical observation date and explicit caveat. These are not necessarily official or deduplicated KDP catalog totals. No sales proxy is inferred.

## public_category_snapshot.csv
Category labels and counts as reported by the tracker. Categories may overlap and may include related labels; do not add them to infer book count, category share, or unique products.

## Selection and quality
The title rows represent a rank-selected public display, not a probability sample. The project preserves missingness and zero prices distinctly, validates numeric ranges and row identities, and compares sample prices only as descriptive statistics. It contains no private KDP report data.
