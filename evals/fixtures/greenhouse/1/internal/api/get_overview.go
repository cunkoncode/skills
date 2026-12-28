package api

import (
	"net/http"

	"example.com/greenhouse/internal/sensor"
)

type GetOverview struct{ store *sensor.Store }

func (h GetOverview) ServeHTTP(w http.ResponseWriter, r *http.Request) {
	houses := map[int][]sensor.Response{}
	for _, s := range h.store.Find(0, "") {
		houses[s.House] = append(houses[s.House], sensor.ToResponse(s))
	}
	reply(w, http.StatusOK, houses)
}
