// Package worker runs the jobs in config/jobs.json.
package worker

import (
	"context"
	"fmt"
	"log"
	"time"
)

// Entry is one line of config/jobs.json.
type Entry struct {
	Name  string `json:"name"`
	Every string `json:"every"`
}

// Run starts every job at once and then at its interval, until ctx ends.
func Run(ctx context.Context, entries []Entry, jobs map[string]func() error) error {
	for _, e := range entries {
		every, err := time.ParseDuration(e.Every)
		if err != nil {
			return fmt.Errorf("job %s: %w", e.Name, err)
		}
		job, ok := jobs[e.Name]
		if !ok {
			log.Printf("job %s: not known, left out", e.Name)
			continue
		}
		go loop(ctx, e.Name, every, job)
	}
	return nil
}

func loop(ctx context.Context, name string, every time.Duration, job func() error) {
	for {
		if err := job(); err != nil {
			log.Printf("job %s: %v", name, err)
		}
		select {
		case <-ctx.Done():
			return
		case <-time.After(every):
		}
	}
}
