# 3. Lock accounts for 15 minutes after 5 failed logins

Date: 2026-09-14
Status: accepted

## Context
Support saw 40 tickets in August from customers locked out for an hour by the old 60-minute lock, most of them people who mistyped on mobile. Security asked for a lock long enough to make password guessing slow.

## Decision
Lock for 15 minutes after 5 consecutive failures. At 5 guesses per 15 minutes an attacker gets 480 guesses a day per account, which security accepted given the password rules. Customers locked by mistake are back in a quarter of an hour.

## Consequences
The counter is per account, not per IP, so an attacker can lock a known account on purpose. Accepted for now; revisit if it is abused.
