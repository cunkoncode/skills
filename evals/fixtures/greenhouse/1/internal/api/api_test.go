package api

import (
	"net/http/httptest"
	"strings"
	"testing"

	"example.com/greenhouse/internal/poll"
	"example.com/greenhouse/internal/sensor"
)

func TestAReadingThatIsPushedShowsInTheList(t *testing.T) {
	store := sensor.NewStore()
	store.Add("air north", 2, "C")
	mux := Routes(store, poll.Poller{Store: store})
	mux.ServeHTTP(httptest.NewRecorder(), httptest.NewRequest("POST", "/sensors/1/reading", strings.NewReader(`{"value": 21.5}`)))
	w := httptest.NewRecorder()
	mux.ServeHTTP(w, httptest.NewRequest("GET", "/sensors?house=2", nil))
	if !strings.Contains(w.Body.String(), `"value":21.5`) {
		t.Error(w.Body.String())
	}
}

func TestOneSensor(t *testing.T) {
	store := sensor.NewStore()
	store.Add("soil 4", 1, "%")
	w := httptest.NewRecorder()
	GetSensor{store}.ServeHTTP(w, httptest.NewRequest("GET", "/sensors/9", nil))
	if w.Code != 404 {
		t.Error(w.Code)
	}
}
