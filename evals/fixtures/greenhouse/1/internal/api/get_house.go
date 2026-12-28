package api

import (
	"net/http"

	"example.com/greenhouse/internal/sensor"
)

type GetHouse struct{ store *sensor.Store }

func (h GetHouse) ServeHTTP(w http.ResponseWriter, r *http.Request) {
	reply(w, http.StatusOK, map[string]any{"house": pathID(r), "sensors": responses(h.store.Find(pathID(r), ""))})
}
