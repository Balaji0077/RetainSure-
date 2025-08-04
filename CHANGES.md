# CHANGES.md

## Major Issues Identified
- SQL injection vulnerabilities
- Plain text passwords
- No input validation
- Poor project structure

## Changes Made
- Added bcrypt for password hashing
- Used parameterized queries
- Created a modular project structure
- Used .env file for configurations

## Trade-offs
- Used SQLite for simplicity

## With More Time
- Add token-based auth
- Add Docker support
