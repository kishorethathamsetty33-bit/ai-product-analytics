-- PostgreSQL; import generated CSV into users first.
CREATE TABLE IF NOT EXISTS users (
 user_id integer PRIMARY KEY, signup_date date NOT NULL,
 channel text NOT NULL, variant text NOT NULL,
 activated integer CHECK (activated IN (0,1)),
 retained_d7 integer CHECK (retained_d7 IN (0,1)),
 CHECK (retained_d7 <= activated)
);
SELECT channel, count(*) AS signups, avg(activated) AS activation_rate,
 avg(retained_d7) AS d7_retention FROM users GROUP BY channel;
SELECT date_trunc('month',signup_date) AS cohort, count(*) AS signups,
 avg(retained_d7) AS d7_retention FROM users GROUP BY 1 ORDER BY 1;
WITH variants AS (
 SELECT variant, count(*) AS n, avg(activated) AS rate FROM users GROUP BY variant
)
SELECT *, rate-lag(rate) OVER (ORDER BY variant) AS absolute_lift FROM variants;
