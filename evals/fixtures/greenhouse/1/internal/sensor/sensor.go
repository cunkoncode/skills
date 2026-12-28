// Package sensor holds the sensors and their last reading.
package sensor

import (
	"errors"
	"sort"
	"strings"
	"sync"
)

var ErrNotFound = errors.New("no such sensor")

type Sensor struct {
	ID        int
	Name      string
	House     int
	Value     float64
	Unit      string
	Failures  int
	Reachable bool
}

// Response is what the screens get.
type Response struct {
	ID        int     `json:"id"`
	Name      string  `json:"name"`
	House     int     `json:"house"`
	Value     float64 `json:"value"`
	Unit      string  `json:"unit"`
	Reachable bool    `json:"reachable"`
}

func ToResponse(s Sensor) Response {
	return Response{ID: s.ID, Name: s.Name, House: s.House, Value: s.Value, Unit: s.Unit, Reachable: s.Reachable}
}

type Store struct {
	mu   sync.Mutex
	next int
	all  map[int]*Sensor
}

func NewStore() *Store { return &Store{next: 1, all: map[int]*Sensor{}} }

func (st *Store) Add(name string, house int, unit string) Sensor {
	st.mu.Lock()
	defer st.mu.Unlock()
	s := &Sensor{ID: st.next, Name: name, House: house, Unit: unit}
	st.all[s.ID] = s
	st.next++
	return *s
}

func (st *Store) Update(id int, change func(*Sensor)) (Sensor, error) {
	st.mu.Lock()
	defer st.mu.Unlock()
	s, ok := st.all[id]
	if !ok {
		return Sensor{}, ErrNotFound
	}
	change(s)
	return *s, nil
}

func (st *Store) Get(id int) (Sensor, error) { return st.Update(id, func(*Sensor) {}) }

func (st *Store) Find(house int, text string) []Sensor {
	st.mu.Lock()
	defer st.mu.Unlock()
	found := []Sensor{}
	for _, s := range st.all {
		if (house == 0 || s.House == house) && strings.Contains(s.Name, text) {
			found = append(found, *s)
		}
	}
	sort.Slice(found, func(i, j int) bool { return found[i].ID < found[j].ID })
	return found
}
