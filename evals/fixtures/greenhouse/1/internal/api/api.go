// Package api serves the sensors as JSON.
package api

import (
	"encoding/json"
	"net/http"
	"strconv"

	"example.com/greenhouse/internal/poll"
	"example.com/greenhouse/internal/sensor"
)

func Routes(store *sensor.Store, poller poll.Poller) *http.ServeMux {
	mux := http.NewServeMux()
	mux.Handle("GET /sensors", ListSensors{store})
	mux.Handle("POST /sensors", AddSensor{store})
	mux.Handle("GET /sensors/{id}", GetSensor{store})
	mux.Handle("PUT /sensors/{id}/name", RenameSensor{store})
	mux.Handle("PUT /sensors/{id}/house", MoveSensor{store})
	mux.Handle("POST /sensors/{id}/reading", PushReading{store, poller})
	mux.Handle("GET /houses/{id}", GetHouse{store})
	mux.Handle("GET /overview", GetOverview{store})
	return mux
}

func reply(w http.ResponseWriter, status int, body any) {
	w.Header().Set("Content-Type", "application/json")
	w.WriteHeader(status)
	json.NewEncoder(w).Encode(body)
}

func fail(w http.ResponseWriter, status int, text string) {
	reply(w, status, map[string]string{"error": text})
}

func pathID(r *http.Request) int {
	id, _ := strconv.Atoi(r.PathValue("id"))
	return id
}

func responses(found []sensor.Sensor) []sensor.Response {
	all := make([]sensor.Response, 0, len(found))
	for _, s := range found {
		all = append(all, sensor.ToResponse(s))
	}
	return all
}
