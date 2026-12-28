package core

import (
	"testing"
	"time"
)

func TestFee(t *testing.T) {
	in := time.Date(2026, 3, 2, 9, 0, 0, 0, time.UTC)
	for _, c := range []struct {
		name  string
		grams int
		days  int
		want  Money
	}{
		{"free at first", 500, 3, 0},
		{"two paid days", 500, 5, 100},
		{"heavy costs double", 12000, 5, 200},
	} {
		got := Fee(Parcel{Grams: c.grams, ReceivedAt: in}, in.AddDate(0, 0, c.days))
		if got != c.want {
			t.Errorf("%s: got %d, want %d", c.name, got, c.want)
		}
	}
}
