package api

import (
	"encoding/json"
	"net/http"
	"time"

	"example.com/depot/internal/core"
	"example.com/depot/internal/infra"
)

func (s *Server) list(w http.ResponseWriter, _ *http.Request, _ Caller) {
	reply(w, http.StatusOK, s.Depot.All())
}

func (s *Server) receive(w http.ResponseWriter, r *http.Request, _ Caller) {
	var in struct {
		Code     string `json:"code"`
		Customer string `json:"customer"`
		Grams    int    `json:"grams"`
	}
	if err := json.NewDecoder(r.Body).Decode(&in); err != nil || in.Code == "" || in.Customer == "" {
		fail(w, http.StatusBadRequest, "code and customer are needed")
		return
	}
	if err := s.Depot.Receive(in.Code, in.Customer, in.Grams); err != nil {
		failWith(w, err)
		return
	}
	reply(w, http.StatusCreated, map[string]string{"code": in.Code})
}

func (s *Server) get(w http.ResponseWriter, r *http.Request, who Caller) {
	p, err := s.Depot.Get(r.PathValue("code"))
	if err == nil && !who.Staff && p.Customer != who.Name {
		err = core.ErrUnknown
	}
	if err != nil {
		failWith(w, err)
		return
	}
	reply(w, http.StatusOK, p)
}

func (s *Server) shelve(w http.ResponseWriter, r *http.Request, _ Caller) {
	if err := s.Depot.Shelve(r.PathValue("code"), r.FormValue("shelf")); err != nil {
		failWith(w, err)
		return
	}
	reply(w, http.StatusOK, map[string]string{"shelf": r.FormValue("shelf")})
}

func (s *Server) hold(w http.ResponseWriter, r *http.Request, _ Caller) {
	if err := s.Depot.Hold(r.PathValue("code"), r.FormValue("reason")); err != nil {
		failWith(w, err)
		return
	}
	reply(w, http.StatusOK, map[string]string{"status": string(core.Held)})
}

func (s *Server) collect(w http.ResponseWriter, r *http.Request, _ Caller) {
	cents, err := s.Depot.Collect(r.PathValue("code"))
	if err != nil {
		failWith(w, err)
		return
	}
	reply(w, http.StatusOK, map[string]core.Money{"cents": cents})
}

func (s *Server) giveBack(w http.ResponseWriter, r *http.Request, _ Caller) {
	if err := s.Depot.Return(r.PathValue("code")); err != nil {
		failWith(w, err)
		return
	}
	reply(w, http.StatusOK, map[string]string{"status": string(core.Returned)})
}

// quote says what the customer would pay today.
func (s *Server) quote(w http.ResponseWriter, r *http.Request, who Caller) {
	p, err := s.Depot.Get(r.PathValue("code"))
	if err == nil && !who.Staff && p.Customer != who.Name {
		err = core.ErrUnknown
	}
	if err != nil {
		failWith(w, err)
		return
	}
	days := int(time.Since(p.ReceivedAt).Hours()/24) - 3
	price := 0.0
	if days > 0 {
		price = float64(days) * 0.5
	}
	reply(w, http.StatusOK, map[string]float64{"euros": price})
}

func (s *Server) stock(w http.ResponseWriter, _ *http.Request) {
	w.Header().Set("Content-Type", "text/csv")
	_ = infra.WriteStock(w, s.Depot.All())
}
