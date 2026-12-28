package infra

import (
	"path/filepath"
	"reflect"
	"testing"
	"time"

	"example.com/depot/internal/core"
)

func TestEventsComeBackInOrder(t *testing.T) {
	path := filepath.Join(t.TempDir(), "journal.jsonl")
	at := time.Date(2026, 3, 2, 9, 0, 0, 0, time.UTC)
	want := []any{
		core.ParcelReceived{Code: "A1", Customer: "ana@example.com", Grams: 700, At: at},
		core.ParcelShelved{Code: "A1", Shelf: "B-04"},
		core.ParcelCollected{Code: "A1", Cents: 50, At: at.AddDate(0, 0, 4)},
	}
	for _, e := range want {
		if err := NewJournal(path).Append(e); err != nil {
			t.Fatal(err)
		}
	}
	var got []any
	if err := NewJournal(path).Replay(func(e any) { got = append(got, e) }); err != nil {
		t.Fatal(err)
	}
	if !reflect.DeepEqual(got, want) {
		t.Errorf("got %v, want %v", got, want)
	}
}
