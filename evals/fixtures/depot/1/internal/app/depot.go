package app

import (
	"fmt"
	"sort"
	"sync"
	"time"

	"example.com/depot/internal/core"
)

// Depot answers what is in the building. It keeps the parcels in memory and rebuilds them from the journal at start.
type Depot struct {
	mu      sync.Mutex
	parcels map[string]core.Parcel
	journal Journal
	Now     func() time.Time
}

// Open rebuilds the depot from its journal.
func Open(j Journal) (*Depot, error) {
	d := &Depot{parcels: map[string]core.Parcel{}, journal: j, Now: time.Now}
	if err := j.Replay(d.apply); err != nil {
		return nil, fmt.Errorf("replay the journal: %w", err)
	}
	return d, nil
}

func (d *Depot) apply(event any) {
	switch e := event.(type) {
	case core.ParcelReceived:
		d.parcels[e.Code] = core.Parcel{Code: e.Code, Customer: e.Customer, Grams: e.Grams, Status: core.Received, ReceivedAt: e.At}
	case core.ParcelShelved:
		d.change(e.Code, func(p *core.Parcel) { p.Shelf, p.Status = e.Shelf, core.Shelved })
	case core.ParcelHeld:
		d.change(e.Code, func(p *core.Parcel) { p.Status = core.Held })
	case core.ParcelCollected:
		d.change(e.Code, func(p *core.Parcel) { p.Status, p.Cents = core.Collected, e.Cents })
	case core.ParcelReturned:
		d.change(e.Code, func(p *core.Parcel) { p.Status = core.Returned })
	}
}

func (d *Depot) change(code string, f func(*core.Parcel)) {
	p := d.parcels[code]
	f(&p)
	d.parcels[code] = p
}

func (d *Depot) record(event any) error {
	if err := d.journal.Append(event); err != nil {
		return fmt.Errorf("record %T: %w", event, err)
	}
	d.apply(event)
	return nil
}

// Get returns one parcel.
func (d *Depot) Get(code string) (core.Parcel, error) {
	d.mu.Lock()
	defer d.mu.Unlock()
	p, ok := d.parcels[code]
	if !ok {
		return p, core.ErrUnknown
	}
	return p, nil
}

// All returns every parcel, sorted by code.
func (d *Depot) All() []core.Parcel {
	d.mu.Lock()
	defer d.mu.Unlock()
	out := make([]core.Parcel, 0, len(d.parcels))
	for _, p := range d.parcels {
		out = append(out, p)
	}
	sort.Slice(out, func(i, j int) bool { return out[i].Code < out[j].Code })
	return out
}
