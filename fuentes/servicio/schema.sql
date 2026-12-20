-- Base de datos del viaje (Cloudflare D1, plan gratuito)
CREATE TABLE IF NOT EXISTS estado (
  viaje    TEXT PRIMARY KEY,             -- hash SHA-256 del código del viaje
  json     TEXT NOT NULL,                -- checks, pendientes, prefs y reservas
  version  INTEGER NOT NULL DEFAULT 0,
  cambiado TEXT DEFAULT CURRENT_TIMESTAMP
);
-- Historial de cambios, para poder deshacer cualquier error
CREATE TABLE IF NOT EXISTS historial (
  id     INTEGER PRIMARY KEY AUTOINCREMENT,
  viaje  TEXT NOT NULL,
  cuando TEXT DEFAULT CURRENT_TIMESTAMP,
  quien  TEXT,
  ops    TEXT NOT NULL
);
