# Auth Database Design Reference

## Short Answer on Security
Using two tables is not insecure by itself.

What matters most is:
- storing only hashed passwords
- using a strong password hashing algorithm
- enforcing unique and foreign key constraints
- protecting authentication flows properly
- not exposing internal IDs unnecessarily

Using `AUTOINCREMENT` for IDs is usually not the real security problem.
A random password-row ID does **not** make password storage meaningfully safer.

## Why Random Password IDs Do Not Add Real Security
Attackers do not become dangerous because they can guess a password row ID.
They become dangerous when:
- passwords are stored in plain text
- hashes are weak or unsalted
- the database is exposed
- the API leaks sensitive data
- authorization is broken

So instead of randomizing password table IDs, prioritize:
- `bcrypt` or `argon2`
- strong unique constraints
- token/session security
- rate limiting
- audit logs

## Recommended Design Choice
For a simple auth system, prefer **one users table** with the password hash stored in it.
This is the most common and practical design.

### Example
```text
users
- id
- name
- email
- password_hash
- is_active
- created_at
- updated_at
- last_login_at
```

This works well because:
- there is one user account record
- one login usually has one active password hash
- queries stay simpler
- integrity is easier to maintain

## When a Separate Password Table Makes Sense
A second table can be useful if you need:
- password history
- forced password rotation
- external identity providers
- advanced auditing of password changes
- multiple credential types per account

In that case, the second table should be modeled as credential history, not just an extra password table.

## Recommended Tables

### `users`
```sql
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    is_active INTEGER NOT NULL DEFAULT 1,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    last_login_at TEXT
);
```

### `user_sessions`
```sql
CREATE TABLE IF NOT EXISTS user_sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    token_hash TEXT NOT NULL UNIQUE,
    expires_at TEXT NOT NULL,
    revoked_at TEXT,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

### Optional `password_history`
```sql
CREATE TABLE IF NOT EXISTS password_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    password_hash TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

## Best Practice Explanation

### One-table auth model
Use this when:
- the app is small or medium-sized
- each user has one active password
- you want a clean and common design

### Two-table auth model
Use this when:
- you need credential history
- you want to track password changes separately
- you plan more advanced enterprise auth rules

If you do use two tables, make the second table meaningful, such as `password_history` or `credentials`.

## About `AUTOINCREMENT`
`AUTOINCREMENT` IDs are fine for internal primary keys in SQLite.

They are not meant to be secret.
Security should not rely on hiding them.

If you need non-guessable public identifiers, add a separate public ID field such as:
- UUID
- ULID
- random token

Example approach:
```sql
ALTER TABLE users ADD COLUMN public_id TEXT UNIQUE;
```

Then:
- use internal integer `id` for joins and performance
- use `public_id` in URLs or external APIs if needed

## Password Storage Rules
- Never store plain-text passwords
- Never encrypt passwords for later decryption; hash them instead
- Use `argon2` or `bcrypt`
- Use library-managed salt handling
- Rehash passwords when algorithm settings change

## Suggested Auth Flow
1. User registers
2. Backend validates email uniqueness
3. Backend hashes password
4. Backend stores user row
5. Backend creates session or token
6. Flet stores only the session token or access token, not the password

## Recommended Minimal Schema for Your Stack
For your current project, the simplest strong starting point is:
- `users`
- `user_sessions`

Optional later additions:
- `password_history`
- `password_reset_tokens`
- `email_verification_tokens`
- `audit_logs`

## Final Recommendation
- Prefer a single `users` table with `password_hash`
- Add a `user_sessions` table for login state
- Keep integer primary keys internally
- Add a separate public random ID only if external exposure needs it
- Focus on strong hashing and safe API design rather than random password-row IDs
