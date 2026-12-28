package api

import (
	"net/http"
	"strconv"

	"example.com/greenhouse/internal/sensor"
)

type ListSensors struct{ store *sensor.Store }

func (h ListSensors) ServeHTTP(w http.ResponseWriter, r *http.Request) {
	house, _ := strconv.Atoi(r.URL.Query().Get("house"))
	reply(w, http.StatusOK, responses(h.store.Find(house, r.URL.Query().Get("name"))))
}
