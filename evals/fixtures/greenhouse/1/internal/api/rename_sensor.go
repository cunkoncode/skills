package api

import (
	"encoding/json"
	"net/http"

	"example.com/greenhouse/internal/sensor"
)

type RenameSensor struct{ store *sensor.Store }

func (h RenameSensor) ServeHTTP(w http.ResponseWriter, r *http.Request) {
	var in struct{ Name string }
	if json.NewDecoder(r.Body).Decode(&in) != nil {
		fail(w, http.StatusBadRequest, "not valid JSON")
		return
	}
	s, err := h.store.Update(pathID(r), func(s *sensor.Sensor) { s.Name = in.Name })
	if err != nil {
		fail(w, http.StatusNotFound, err.Error())
		return
	}
	reply(w, http.StatusOK, sensor.ToResponse(s))
}
