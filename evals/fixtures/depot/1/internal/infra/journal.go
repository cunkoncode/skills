package infra

import (
	"bufio"
	"encoding/json"
	"errors"
	"fmt"
	"io/fs"
	"log"
	"os"
	"path/filepath"
	"reflect"

	"example.com/depot/internal/core"
)

// Journal is a file with one event per line. It is never rewritten.
type Journal struct {
	path  string
	types map[string]reflect.Type
}

type line struct {
	Kind string          `json:"kind"`
	Data json.RawMessage `json:"data"`
}

// NewJournal opens the journal at path. The file may not exist yet.
func NewJournal(path string) *Journal {
	j := &Journal{path: path, types: map[string]reflect.Type{}}
	for _, e := range []any{
		core.ParcelReceived{}, core.ParcelShelved{}, core.ParcelHeld{}, core.ParcelCollected{}, core.ParcelReturned{},
	} {
		t := reflect.TypeOf(e)
		j.types[t.Name()] = t
	}
	return j
}

// Append writes one event and waits until it is on the disk.
func (j *Journal) Append(event any) error {
	data, err := json.Marshal(event)
	if err != nil {
		return err
	}
	b, err := json.Marshal(line{Kind: reflect.TypeOf(event).Name(), Data: data})
	if err != nil {
		return err
	}
	if err := os.MkdirAll(filepath.Dir(j.path), 0o755); err != nil {
		return err
	}
	f, err := os.OpenFile(j.path, os.O_APPEND|os.O_CREATE|os.O_WRONLY, 0o644)
	if err != nil {
		return err
	}
	if _, err := f.Write(append(b, '\n')); err != nil {
		return errors.Join(err, f.Close())
	}
	return errors.Join(f.Sync(), f.Close())
}

// Replay calls apply for every event, oldest first. It passes over a kind that it does not know,
// so that a machine can go back to the version before.
func (j *Journal) Replay(apply func(event any)) error {
	f, err := os.Open(j.path)
	if errors.Is(err, fs.ErrNotExist) {
		return nil
	}
	if err != nil {
		return err
	}
	defer f.Close()
	s := bufio.NewScanner(f)
	for n := 1; s.Scan(); n++ {
		var l line
		if err := json.Unmarshal(s.Bytes(), &l); err != nil {
			return fmt.Errorf("line %d: %w", n, err)
		}
		t, ok := j.types[l.Kind]
		if !ok {
			log.Printf("journal line %d: passed over %s", n, l.Kind)
			continue
		}
		v := reflect.New(t)
		if err := json.Unmarshal(l.Data, v.Interface()); err != nil {
			return fmt.Errorf("line %d: %w", n, err)
		}
		apply(v.Elem().Interface())
	}
	return s.Err()
}
