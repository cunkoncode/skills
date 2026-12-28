package api

import (
	"encoding/json"
	"net/http"

	"example.com/greenhouse/internal/sensor"
)

type MoveSensor struct{ store *sensor.Store }

func (h MoveSensor) ServeHTTP(w http.ResponseWriter, r *http.Request) {
	var in struct{ House int }
	if json.NewDecoder(r.Body).Decode(&in) != nil {
		fail(w, http.StatusBadRequest, "not valid JSON")
		return
	}
	s, err := h.store.Update(pathID(r), func(s *sensor.Sensor) { s.House = in.House })
	if err != nil {
		fail(w, http.StatusNotFound, err.Error())
		return
	}
	reply(w, http.StatusOK, sensor.ToResponse(s))
}
