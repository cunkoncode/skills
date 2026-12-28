package sensor

import "testing"

func TestResponseShowsTheLastReading(t *testing.T) {
	got := ToResponse(Sensor{ID: 3, Name: "air north", House: 2, Value: 21.5, Unit: "C", Reachable: true})
	if got.Value != 21.5 || !got.Reachable {
		t.Errorf("got %+v", got)
	}
}
