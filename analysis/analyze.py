"""Reproduce historical public snapshot statistics; no network or private inputs."""
from pathlib import Path
import csv,sqlite3,json,statistics
from decimal import Decimal
ROOT=Path(__file__).resolve().parents[1]
def rows(name):
 with (ROOT/'data'/name).open(encoding='utf8',newline='') as f:return list(csv.DictReader(f))
titles=rows('public_title_sample.csv');catalog=rows('public_catalog_snapshot.csv');categories=rows('public_category_snapshot.csv')
assert len(titles)==len({r['sample_id'] for r in titles})==10
assert all(x['snapshot_date']=='2026-12-23' and x['source_id']=='KDPTOP' for x in titles+catalog+categories)
def cents(s):
 d=Decimal(s);assert d>=0 and d==d.quantize(Decimal('0.01'));return int(d*100)
conn=sqlite3.connect(':memory:')
conn.executescript("""
CREATE TABLE title_sample(id TEXT PRIMARY KEY,label TEXT,price_cents INTEGER CHECK(price_cents>=0),month TEXT,review_count INTEGER,rating REAL);
CREATE TABLE catalog_snapshot(metric TEXT PRIMARY KEY,value REAL,unit TEXT);
CREATE TABLE category_snapshot(category_label TEXT PRIMARY KEY,reported_count INTEGER);
""")
for r in titles:
 rc=int(r['review_count']) if r['review_count'] else None
 rt=float(r['rating_out_of_5']) if r['rating_out_of_5'] else None
 assert rc is None or rc>=0
 assert rt is None or 1<=rt<=5
 conn.execute("INSERT INTO title_sample VALUES(?,?,?,?,?,?)",(r['sample_id'],r['title_label'],cents(r['price_usd']),r['displayed_month'],rc,rt))
conn.executemany("INSERT INTO catalog_snapshot VALUES(?,?,?)",[(r['metric'],float(r['value']),r['unit']) for r in catalog])
conn.executemany("INSERT INTO category_snapshot VALUES(?,?)",[(r['category_label'],int(r['reported_count'])) for r in categories])
qs=(ROOT/'analysis/queries.sql').read_text()
# Remove SQL comments before splitting so each result remains a query.
q=[x.strip() for x in '\n'.join(line for line in qs.splitlines() if not line.strip().startswith('--')).split(';') if x.strip()]
assert len(q)==5
total,rc,rt,free,paid=conn.execute(q[0]).fetchone()
tiers={f'{p/100:.2f}':n for p,n in conn.execute(q[1])}
ordered=[p[0] for p in conn.execute(q[2])]
cat={k:v for k,v,u in conn.execute(q[3])}
cat_labels=dict(conn.execute(q[4]))
sample={'rows':total,'displayed_free':free,'displayed_paid':paid,'review_count_observed':rc,'review_count_missing':total-rc,'rating_observed':rt,'rating_missing':total-rt,'median_all_usd':statistics.median(ordered)/100,'median_paid_usd':statistics.median([p for p in ordered if p>0])/100,'price_tiers':tiers}
# Independent native Python assertions from parsed inputs, not SQL result reconstruction.
pys=[cents(r['price_usd']) for r in titles]
assert total==10 and free==pys.count(0)==1 and paid==9
assert rc==sum(bool(r['review_count']) for r in titles)==2
assert rt==sum(bool(r['rating_out_of_5']) for r in titles)==2
assert sample['median_all_usd']==statistics.median(pys)/100==.99
assert sample['median_paid_usd']==.99 and sum(tiers.values())==10
assert tiers=={'0.00':1,'0.99':5,'2.99':2,'3.49':1,'3.99':1}
assert cat['tracked_books']==109 and cat['books_on_lists_last_30d']==38
assert cat['median_price']==2.99 and cat['middle_50pct_price_lower']==.99 and cat['middle_50pct_price_upper']==3.99
assert len(cat_labels)==6
result={'status':'PASS','source':'Historical third-party display; 2026-12-23','sample':sample,'tracker_reported':cat,'overlapping_category_counts':cat_labels,'qa':'SQL aggregates compared with separately computed Python counts/median; missing review data retained as null; prices grouped by integer cents; no private data, sales or royalty inference.'}
(ROOT/'analysis/results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
