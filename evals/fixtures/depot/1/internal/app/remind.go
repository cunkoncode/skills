package app

import (
	"log"
	"time"

	"example.com/depot/internal/core"
)

const remindAfter = 5 * 24 * time.Hour

// Remind writes to every customer whose parcel has been here for five days or more.
func (d *Depot) Remind(n Notice, out Outbox) error {
	for _, p := range d.All() {
		if p.Status != core.Shelved || d.Now().Sub(p.ReceivedAt) < remindAfter {
			continue
		}
		text, err := n.Text(p)
		if err != nil {
			log.Printf("remind %s: %v", p.Code, err)
			continue
		}
		if err := out.Put(p.Customer, text); err != nil {
			log.Printf("remind %s: %v", p.Code, err)
		}
	}
	return nil
}
