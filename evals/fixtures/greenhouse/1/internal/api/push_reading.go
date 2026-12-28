package api

import (
	"encoding/json"
	"net/http"

	"example.com/greenhouse/internal/poll"
	"example.com/greenhouse/internal/sensor"
)

type PushReading struct {
	store  *sensor.Store
	poller poll.Poller
}

func (h PushReading) ServeHTTP(w http.ResponseWriter, r *http.Request) {
	var in struct{ Value float64 }
	if json.NewDecoder(r.Body).Decode(&in) != nil {
		fail(w, http.StatusBadRequest, "not valid JSON")
		return
	}
	if err := h.poller.Save(pathID(r), in.Value); err != nil {
		fail(w, http.StatusNotFound, err.Error())
		return
	}
	s, _ := h.store.Get(pathID(r))
	reply(w, http.StatusOK, sensor.ToResponse(s))
}
