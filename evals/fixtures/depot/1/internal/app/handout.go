package app

import "example.com/depot/internal/core"

// Collect hands a parcel to its customer and returns what they pay, in cents.
func (d *Depot) Collect(code string) (int, error) {
	d.mu.Lock()
	defer d.mu.Unlock()
	p, ok := d.parcels[code]
	switch {
	case !ok:
		return 0, core.ErrUnknown
	case !p.Here():
		return 0, core.ErrGone
	case p.Status == core.Held:
		return 0, core.ErrHeld
	}
	fee := core.Fee(p, d.Now())
	return fee, d.record(core.ParcelCollected{Code: code, Cents: fee, At: d.Now()})
}

// Return gives a parcel back to the carrier.
func (d *Depot) Return(code string) error {
	d.mu.Lock()
	defer d.mu.Unlock()
	e := core.ParcelReturned{Code: code, At: d.Now()}
	d.journal.Append(e)
	d.apply(e)
	return nil
}
