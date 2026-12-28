# API

This powerful document outlines everything you need in order to seamlessly leverage our API.

## Log in

`POST /login` with `username` and `password`. You get a `token` that is valid for 24 hours.

## Book a room

`POST /bookings` with `room_id`, `starts_at`, `ends_at` and `title`. It returns `200` and the new booking.

A booking can be up to 4 hours. When the room is taken you get `409`.

## Cancel

`DELETE /bookings/{id}`. Anyone who is logged in can cancel a booking.
