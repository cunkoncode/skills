package api

import (
	"encoding/json"
	"net/http"

	"example.com/greenhouse/internal/sensor"
)

type AddSensor struct{ store *sensor.Store }

func (h AddSensor) ServeHTTP(w http.ResponseWriter, r *http.Request) {
	var in struct {
		Name  string
		House int
		Unit  string
	}
	if json.NewDecoder(r.Body).Decode(&in) != nil || in.Name == "" {
		fail(w, http.StatusBadRequest, "name, house and unit are needed")
		return
	}
	reply(w, http.StatusCreated, sensor.ToResponse(h.store.Add(in.Name, in.House, in.Unit)))
}
