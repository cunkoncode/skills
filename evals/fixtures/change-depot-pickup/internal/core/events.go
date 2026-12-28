package core

import "time"

// ParcelReceived is recorded when a carrier hands over a parcel.
type ParcelReceived struct {
	Code     string    `json:"code"`
	Customer string    `json:"customer"`
	Grams    int       `json:"grams"`
	At       time.Time `json:"at"`
}

// ParcelShelved is recorded when a parcel gets its place.
type ParcelShelved struct {
	Code  string `json:"code"`
	Shelf string `json:"shelf"`
}

// ParcelHeld is recorded when a parcel may not be handed out.
type ParcelHeld struct {
	Code   string `json:"code"`
	Reason string `json:"reason"`
}

// ParcelPickedUp is recorded when the customer picks the parcel up and pays.
type ParcelPickedUp struct {
	Code  string    `json:"code"`
	Cents int       `json:"cents"`
	At    time.Time `json:"at"`
}

// ParcelReturned is recorded when the parcel goes back to the carrier.
type ParcelReturned struct {
	Code string    `json:"code"`
	At   time.Time `json:"at"`
}
