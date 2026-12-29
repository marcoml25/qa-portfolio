.headers on
.mode list
CREATE TABLE orders(id INTEGER PRIMARY KEY, due_cents INTEGER NOT NULL);
CREATE TABLE payments(id INTEGER PRIMARY KEY, order_id INTEGER, kind TEXT, cents INTEGER);
INSERT INTO orders VALUES (101,1500),(102,1500),(103,1500),(104,1500),(105,1500);
INSERT INTO payments VALUES
 (1,101,'capture',1500),(2,102,'capture',1500),(3,102,'capture',1500),
 (4,103,'decline',1500),(5,104,'capture',2000),(6,104,'refund',500),
 (7,105,'capture',1200);
WITH totals AS (
 SELECT o.id, o.due_cents,
 SUM(CASE p.kind WHEN 'capture' THEN p.cents WHEN 'refund' THEN -p.cents ELSE 0 END) AS net_cents,
 SUM(CASE WHEN p.kind='capture' THEN 1 ELSE 0 END) AS captures
 FROM orders o LEFT JOIN payments p ON p.order_id=o.id
 GROUP BY o.id,o.due_cents
)
SELECT id,due_cents,net_cents,captures,net_cents-due_cents AS delta_cents
FROM totals WHERE due_cents<>net_cents OR captures>1 ORDER BY id;
