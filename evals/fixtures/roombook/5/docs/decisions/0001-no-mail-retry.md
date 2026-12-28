# 1. Do not send a mail again when it fails

2026-02-09, decided by Chi and the mail team.

The mail server accepts a message and sometimes answers only after our timeout. When we tried again, people got the same mail up to three times. The mail server queues and repeats by itself, so we send once and give up on an error.

A lost confirmation is acceptable, because the booking shows in the calendar page.
