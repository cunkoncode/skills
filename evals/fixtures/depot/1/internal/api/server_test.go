package api

import (
	"net/http/httptest"
	"path/filepath"
	"testing"

	"example.com/depot/internal/app"
	"example.com/depot/internal/infra"
)

func TestACustomerSeesOnlyTheirOwnParcel(t *testing.T) {
	d, err := app.Open(infra.NewJournal(filepath.Join(t.TempDir(), "j")))
	if err != nil {
		t.Fatal(err)
	}
	_ = d.Receive("A1", "ana@example.com", 700)
	s := Server{Depot: d, Tokens: map[string]Caller{"a": {Name: "ana@example.com"}, "b": {Name: "binh@example.com"}}}
	for token, want := range map[string]int{"a": 200, "b": 404, "": 401} {
		r := httptest.NewRequest("GET", "/parcels/A1", nil)
		r.Header.Set("Authorization", "Bearer "+token)
		w := httptest.NewRecorder()
		s.Routes().ServeHTTP(w, r)
		if w.Code != want {
			t.Errorf("token %q: got %d, want %d", token, w.Code, want)
		}
	}
}
