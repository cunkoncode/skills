# 🚀 Roombook: Seamless Meeting Room Management

In today's fast-paced workplace, finding the right meeting room is more crucial than ever. **Roombook** is not just a booking tool, it's a complete paradigm shift that empowers teams to collaborate effortlessly.

## ✨ Key Features

- **Robust Conflict Detection:** Roombook leverages a robust conflict detection mechanism, ensuring that no two teams ever clash over the same room.
- **Smart Limits:** Bookings are thoughtfully capped at 3 hours, fostering fair access for everyone. Admins can cancel any booking.
- **Seamless Notifications:** Users receive a confirmation mail — but only when `SMTP_HOST` is set, and a mail that fails is not sent again.
- **Insightful Reporting:** Facilities gets a weekly usage report, highlighting how rooms are utilized.

## 🏁 Getting Started

Getting up and running is a breeze:

```
python3 -m roombook.seed /tmp/rb.db
python3 -m roombook.server --port 8080 --db /tmp/rb.db
```

It's worth noting that tokens are kept in memory, so everyone has to log in again after a restart.

## 🌟 Conclusion

Whether you're a small startup or a large enterprise, Roombook has you covered. The future of meeting rooms is here!
