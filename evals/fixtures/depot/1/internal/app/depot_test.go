package app

import (
	"errors"
	"testing"
	"time"

	"example.com/depot/internal/core"
)

type memory struct{ events []any }

func (m *memory) Append(e any) error { m.events = append(m.events, e); return nil }
func (m *memory) Replay(apply func(any)) error {
	for _, e := range m.events {
		apply(e)
	}
	return nil
}

func open(t *testing.T, m *memory) *Depot {
	t.Helper()
	d, err := Open(m)
	if err != nil {
		t.Fatal(err)
	}
	return d
}

func TestAParcelIsCollectedOnce(t *testing.T) {
	d := open(t, &memory{})
	if err := d.Receive("A1", "ana@example.com", 700); err != nil {
		t.Fatal(err)
	}
	if err := d.Shelve("A1", "B-04"); err != nil {
		t.Fatal(err)
	}
	if _, err := d.Collect("A1"); err != nil {
		t.Fatal(err)
	}
	if _, err := d.Collect("A1"); !errors.Is(err, core.ErrGone) {
		t.Errorf("got %v, want %v", err, core.ErrGone)
	}
}

func TestAHeldParcelStays(t *testing.T) {
	d := open(t, &memory{})
	_ = d.Receive("A1", "ana@example.com", 700)
	_ = d.Hold("A1", "damaged")
	if _, err := d.Collect("A1"); !errors.Is(err, core.ErrHeld) {
		t.Errorf("got %v, want %v", err, core.ErrHeld)
	}
}

func TestADepotIsRebuiltFromItsJournal(t *testing.T) {
	m := &memory{}
	d := open(t, m)
	d.Now = func() time.Time { return time.Date(2026, 3, 2, 9, 0, 0, 0, time.UTC) }
	_ = d.Receive("A1", "ana@example.com", 700)
	d.Now = func() time.Time { return time.Date(2026, 3, 8, 9, 0, 0, 0, time.UTC) }
	if fee, _ := d.Collect("A1"); fee != 150 {
		t.Fatalf("fee %d", fee)
	}
	p, err := open(t, m).Get("A1")
	if err != nil || p.Status != core.Collected || p.Cents != 150 {
		t.Errorf("got %+v, %v", p, err)
	}
}
