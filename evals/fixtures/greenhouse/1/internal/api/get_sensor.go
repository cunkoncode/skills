package api

import (
	"net/http"

	"example.com/greenhouse/internal/sensor"
)

type GetSensor struct{ store *sensor.Store }

func (h GetSensor) ServeHTTP(w http.ResponseWriter, r *http.Request) {
	s, err := h.store.Get(pathID(r))
	if err != nil {
		fail(w, http.StatusNotFound, err.Error())
		return
	}
	reply(w, http.StatusOK, sensor.ToResponse(s))
}
