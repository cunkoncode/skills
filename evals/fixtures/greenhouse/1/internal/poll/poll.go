// Package poll keeps the readings up to date.
package poll

import (
	"context"
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"time"

	"example.com/greenhouse/internal/sensor"
)

const (
	interval    = 10 * time.Second
	maxFailures = 4
)

type Poller struct {
	Store   *sensor.Store
	Gateway string
	Alarm   func(text string)
}

func (p Poller) Run(ctx context.Context) {
	tick := time.NewTicker(interval)
	defer tick.Stop()
	for {
		select {
		case <-ctx.Done():
			return
		case <-tick.C:
			for _, s := range p.Store.Find(0, "") {
				p.read(s.ID)
			}
		}
	}
}

func (p Poller) read(id int) {
	client := http.Client{Timeout: 3 * time.Second}
	res, err := client.Get(fmt.Sprintf("%s/sensors/%d", p.Gateway, id))
	if err != nil {
		p.failed(id)
		return
	}
	defer res.Body.Close()
	var reading struct {
		Value *float64 `json:"value"`
	}
	if res.StatusCode != http.StatusOK || json.NewDecoder(res.Body).Decode(&reading) != nil {
		p.failed(id)
		return
	}
	if reading.Value == nil {
		log.Printf("sensor %d: the gateway has no value", id)
		return
	}
	p.Save(id, *reading.Value)
}

// Save stores a reading. Some gateways also push a reading when it changes, and that comes here too.
func (p Poller) Save(id int, value float64) error {
	_, err := p.Store.Update(id, func(s *sensor.Sensor) {
		s.Value, s.Failures, s.Reachable = value, 0, true
	})
	return err
}

func (p Poller) failed(id int) {
	s, err := p.Store.Update(id, func(s *sensor.Sensor) {
		s.Failures++
		if s.Failures >= maxFailures {
			s.Reachable = false
		}
	})
	if err == nil && s.Failures == maxFailures {
		p.Alarm(fmt.Sprintf("%s in house %d does not answer", s.Name, s.House))
	}
}
