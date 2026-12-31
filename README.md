# Vinayak Singh | Public KDP Catalog Analytics

**Public-data portfolio case study • Historical snapshot dated December 23, 2026**

![Public catalog analytics dashboard; historical third-party data, not an Amazon screenshot](images/public_catalog_snapshot.png)

## Business question

How can a publishing analyst turn incomplete public book-catalog information into a reproducible inventory of observed pricing, category presence and data-quality limitations, while avoiding unsupported sales or royalty claims?

This is a descriptive historical case study of the reported Vinayak Singh author profile. It uses only the public third-party observations supplied for this project, not a KDP login, revenue report, private manuscript, screenshot, or report from a separate account.

**Public source:** [KDPTop historical author tracker](https://kdptop.com/kdp/authors/vinayak-singh-05d7e03b/) (as displayed December 23, 2026).

**Reported storefront:** [Amazon author store](https://www.amazon.com/stores/author/B0H6J77TSG/allbooks). This link was reported by the third-party source; direct Amazon verification was blocked. The historical values below are not updated live and are not official Amazon KDP figures.

## Key observations

| Historical tracker-reported measure | Value |
|---|---:|
| Tracked books | 109 |
| Books appearing on tracked lists in preceding 30 days | 38 |
| Catalog-level median price | $2.99 |
| Reported middle 50% of prices | $0.99–$3.99 |

These are tracker-reported counts and descriptive price statistics. They **do not** establish official catalog size, unique ASIN count, sales, royalties, or current rankings.

### Separately: ten displayed title rows

| Displayed price (USD) | Sample count |
|---|---:|
| $0.00 (free) | 1 |
| $0.99 | 5 |
| $2.99 | 2 |
| $3.49 | 1 |
| $3.99 | 1 |
| **Total** | **10** |

The selected sample median is $0.99, even after excluding the one displayed free-price title. This differs from the tracker-reported catalog-level median of $2.99. The distinction matters: the sample is rank-selected, not representative, so it cannot support an inference that the catalog should be repriced.

Of ten rows, only two show review counts and ratings; eight are missing. Missing review information is **not** zero reviews or zero rating. The free-price entry does not imply zero sales. No review average is interpreted from just two observed rows.

### Category visibility (historical, separate labels)

The tracker reported Workbooks 34, Study guides 34, Study skills 33, Studying/workbooks 32, Grammar 27 and Words/language/grammar 25. These labels can overlap; they must not be summed or treated as mutually exclusive market shares. No chart implies unique category ownership.

## Analytics process

1. Preserve supplied source observations in separate CSVs for catalog metrics, title sample and category labels.
2. Shorten title labels for readability and assign local sample IDs; these are not ASINs.
3. Validate source dates, ID uniqueness **within this table only**, price ranges and missing review/rating values.
4. Load structured tables into in-memory SQLite. Compute display-price tiers using integer cents, count review/rating coverage, and calculate the sample median.
5. Independently verify counts and medians in Python; generate a static dashboard from checked results.
6. Keep tracker-reported catalog summaries distinct from calculated sample metrics and do not sum categories.

The SQL and Python assertions agree: ten rows, one free-price row, nine paid-price rows, five at $0.99, sample median $0.99, two observed review-count/rating rows and eight missing. See [results](analysis/results.json), [data dictionary](data/DATA_DICTIONARY.md), and [sources](data/SOURCES.md).

## Decisions supported — and not supported

- **Supported:** use the historical pricing range and category labels as starting hypotheses for a later listing audit. Improve data completeness and obtain an authorized, current, complete dataset before comparison.
- **Supported:** investigate why observed price tiers differ between the selected ten rows and the reported overall median; do not infer causal performance.
- **Not supported:** choosing a profitable price, estimating revenue, judging book quality, claiming that a category is a bestseller, or deciding which books to remove. These require private owner-authorized metrics and appropriate context.
- **Possible owner-local follow-up:** record reporting period, own authorized title ID, marketplace, format, paid units, return/refund units, net royalty, currency, price and missingness flag from a permitted export; keep identifiable/financial data outside this public repository. Use a private workspace and reconcile totals against official dashboard data, never merge different author/accounts by name alone. This repo intentionally includes no private report or example earnings.

## Reproducibility

Python 3.11+; standard-library SQLite and CSV. Visualization additionally uses Matplotlib.

```bash
python -m pip install -r requirements.txt
python analysis/analyze.py
python analysis/preview.py
```

No network request, login or API key is needed. The script reads only the historical CSV files included here. Source metadata is not refreshed automatically. The PNG is a static generated preview, **not** an Amazon screenshot.

## Project structure

```
data/        historical source CSVs, data dictionary, source notes
analysis/    SQL queries, independent Python validation, results, chart generator
images/      dashboard preview
README.md    case study and decisions
requirements.txt
MANIFEST.sha256
```

## Limitations

No direct official Amazon verification; no representative sample, publication date verification beyond displayed month labels, unique-product deduplication, sales or royalty data, review interpretation, or current market claim. Values are historical as of the supplied observation date. If reporting new observations in the future, preserve the old snapshot separately with its original date and source.
