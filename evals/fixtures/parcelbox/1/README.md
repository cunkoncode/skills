# parcelbox

Parcel boxes in the lobbies of about 80 apartment buildings. A courier puts a parcel in a box, and the resident opens it with the app.

- `server/`: ASP.NET service, C#, PostgreSQL. The app and the units talk to it. Several housing companies share one installation and must not see each other's residents.
- `app/`: Flutter app for residents, Android and iOS, about 9,000 users. A release takes some days until most phones have it.
- `unit/`: C++ daemon on the small Linux computer in each cabinet. It opens the doors and keeps working when the network is down. An update goes out over mobile data at night.
- `export/`: Java program that finance runs once a month to write the invoice file of each housing company.
