// Package core holds the types and rules of a pick-up point.
package core

import (
	"errors"
	"time"
)

// Status says where a parcel is in its life.
type Status string

// The states of a parcel.
const (
	Received  Status = "received"
	Shelved   Status = "shelved"
	Held      Status = "held"
	Collected Status = "collected"
	Returned  Status = "returned"
)

// Errors a use case can return.
var (
	ErrUnknown   = errors.New("no such parcel")
	ErrDuplicate = errors.New("the parcel is already here")
	ErrGone      = errors.New("the parcel has left")
	ErrHeld      = errors.New("the parcel is held")
)

// Parcel is one parcel as it is now.
type Parcel struct {
	Code       string    `json:"code"`
	Customer   string    `json:"customer"`
	Grams      int       `json:"grams"`
	Shelf      string    `json:"shelf"`
	Status     Status    `json:"status"`
	ReceivedAt time.Time `json:"received_at"`
	Cents      Money     `json:"cents"`
}

// Here reports whether the parcel is still in the building.
func (p Parcel) Here() bool {
	return p.Status != Collected && p.Status != Returned
}
