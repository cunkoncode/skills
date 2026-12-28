// Package api serves the depot over HTTP.
package api

import (
	"encoding/json"
	"errors"
	"log"
	"net/http"
	"strings"

	"example.com/depot/internal/app"
	"example.com/depot/internal/core"
)

// Caller is who a token belongs to.
type Caller struct {
	Name  string `json:"name"`
	Staff bool   `json:"staff"`
}

// Server holds what the handlers need.
type Server struct {
	Depot  *app.Depot
	Tokens map[string]Caller
	Photos Photos
}

// Routes returns the handler of the whole API.
func (s *Server) Routes() http.Handler {
	m := http.NewServeMux()
	m.HandleFunc("GET /healthz", func(w http.ResponseWriter, _ *http.Request) { w.WriteHeader(http.StatusNoContent) })
	m.HandleFunc("GET /parcels", s.staff(s.list))
	m.HandleFunc("POST /parcels", s.staff(s.receive))
	m.HandleFunc("GET /parcels/{code}", s.known(s.get))
	m.HandleFunc("POST /parcels/{code}/shelve", s.staff(s.shelve))
	m.HandleFunc("POST /parcels/{code}/hold", s.staff(s.hold))
	m.HandleFunc("POST /parcels/{code}/collect", s.staff(s.collect))
	m.HandleFunc("POST /parcels/{code}/return", s.known(s.giveBack))
	m.HandleFunc("GET /parcels/{code}/quote", s.known(s.quote))
	m.HandleFunc("PUT /parcels/{code}/photo", s.staff(s.putPhoto))
	m.HandleFunc("GET /parcels/{code}/photo", s.known(s.getPhoto))
	m.HandleFunc("GET /stock.csv", s.stock)
	return m
}

type handler func(w http.ResponseWriter, r *http.Request, who Caller)

func (s *Server) known(h handler) http.HandlerFunc {
	return func(w http.ResponseWriter, r *http.Request) {
		who, ok := s.Tokens[strings.TrimPrefix(r.Header.Get("Authorization"), "Bearer ")]
		if !ok {
			fail(w, http.StatusUnauthorized, "log in first")
			return
		}
		h(w, r, who)
	}
}

func (s *Server) staff(h handler) http.HandlerFunc {
	return s.known(func(w http.ResponseWriter, r *http.Request, who Caller) {
		if !who.Staff {
			fail(w, http.StatusForbidden, "only for staff")
			return
		}
		h(w, r, who)
	})
}

func reply(w http.ResponseWriter, status int, v any) {
	w.Header().Set("Content-Type", "application/json")
	w.WriteHeader(status)
	if err := json.NewEncoder(w).Encode(v); err != nil {
		log.Printf("answer: %v", err)
	}
}

func fail(w http.ResponseWriter, status int, text string) {
	reply(w, status, map[string]string{"error": text})
}

func failWith(w http.ResponseWriter, err error) {
	switch {
	case errors.Is(err, core.ErrUnknown):
		fail(w, http.StatusNotFound, err.Error())
	case errors.Is(err, core.ErrDuplicate), errors.Is(err, core.ErrGone), errors.Is(err, core.ErrHeld):
		fail(w, http.StatusConflict, err.Error())
	default:
		log.Printf("api: %v", err)
		fail(w, http.StatusInternalServerError, "something went wrong")
	}
}
