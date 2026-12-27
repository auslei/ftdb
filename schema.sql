PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS brokers (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  website TEXT,
  market TEXT NOT NULL CHECK (market IN ('AU','US')),
  category TEXT,
  opt_out_url TEXT,
  privacy_email TEXT,
  method TEXT NOT NULL DEFAULT 'unknown'
    CHECK (method IN ('unknown','form','captcha_form','email','other')),
  priority INTEGER NOT NULL DEFAULT 2 CHECK (priority IN (1,2,3)),
  notes TEXT,
  source TEXT,
  last_checked TEXT,
  UNIQUE (name, market)
);

CREATE TABLE IF NOT EXISTS requests (
  id INTEGER PRIMARY KEY,
  broker_id INTEGER NOT NULL REFERENCES brokers(id),
  kind TEXT NOT NULL CHECK (kind IN ('form','removal_email','captcha_complaint')),
  status TEXT NOT NULL DEFAULT 'todo'
    CHECK (status IN ('todo','needs_user','sent','confirmed','refused')),
  sent_at TEXT,
  follow_up_at TEXT,
  notes TEXT,
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
