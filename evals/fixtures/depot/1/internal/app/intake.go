package app

import "example.com/depot/internal/core"

// Receive takes a parcel in.
func (d *Depot) Receive(code, customer string, grams int) error {
	d.mu.Lock()
	defer d.mu.Unlock()
	if p, ok := d.parcels[code]; ok && p.Here() {
		return core.ErrDuplicate
	}
	return d.record(core.ParcelReceived{Code: code, Customer: customer, Grams: grams, At: d.Now()})
}

// Shelve gives a parcel its place.
func (d *Depot) Shelve(code, shelf string) error {
	d.mu.Lock()
	defer d.mu.Unlock()
	if p, ok := d.parcels[code]; !ok {
		return core.ErrUnknown
	} else if !p.Here() {
		return core.ErrGone
	}
	return d.record(core.ParcelShelved{Code: code, Shelf: shelf})
}

// Hold stops a parcel from being handed out.
func (d *Depot) Hold(code, reason string) error {
	d.mu.Lock()
	defer d.mu.Unlock()
	if _, ok := d.parcels[code]; !ok {
		return core.ErrUnknown
	}
	return d.record(core.ParcelHeld{Code: code, Reason: reason})
}
