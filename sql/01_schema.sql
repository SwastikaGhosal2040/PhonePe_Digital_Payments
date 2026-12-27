-- Tables for the five CSVs used by 02_analysis.sql.
-- "count" is stored as txn_count to avoid clashing with the SQL function.

CREATE TABLE agg_trans (
    state            VARCHAR(60) NOT NULL,
    year             INTEGER     NOT NULL,
    quarter          INTEGER     NOT NULL,
    transaction_type VARCHAR(20) NOT NULL,
    txn_count        BIGINT      NOT NULL,
    PRIMARY KEY (state, year, quarter, transaction_type)
);

CREATE TABLE agg_user (
    state            VARCHAR(60) NOT NULL,
    year             INTEGER     NOT NULL,
    quarter          INTEGER     NOT NULL,
    registered_count BIGINT      NOT NULL,
    PRIMARY KEY (state, year, quarter)
);

CREATE TABLE agg_merchant (
    state            VARCHAR(60) NOT NULL,
    year             INTEGER     NOT NULL,
    quarter          INTEGER     NOT NULL,
    registered_count BIGINT      NOT NULL,
    PRIMARY KEY (state, year, quarter)
);

CREATE TABLE map_trans (
    state     VARCHAR(60)      NOT NULL,
    year      INTEGER          NOT NULL,
    quarter   INTEGER          NOT NULL,
    district  VARCHAR(80)      NOT NULL,
    txn_count BIGINT           NOT NULL,
    amount    DOUBLE PRECISION NOT NULL,  -- rupees
    PRIMARY KEY (state, year, quarter, district)
);

CREATE TABLE map_user (
    state            VARCHAR(60) NOT NULL,
    year             INTEGER     NOT NULL,
    quarter          INTEGER     NOT NULL,
    district         VARCHAR(80) NOT NULL,
    registered_count BIGINT      NOT NULL,
    PRIMARY KEY (state, year, quarter, district)
);
