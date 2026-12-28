// Package infra reaches files for the use cases.
package infra

import (
	"encoding/json"
	"fmt"
	"os"
)

// Config is config/depot.json.
type Config struct {
	Listen     string `json:"listen"`
	Journal    string `json:"journal"`
	Outbox     string `json:"outbox"`
	Stock      string `json:"stock"`
	CarrierDir string `json:"carrier_dir"`
	Notice     string `json:"notice"`
	Jobs       string `json:"jobs"`
	Tokens     string `json:"tokens"`
	PhotoDir   string `json:"photo_dir"`
	Archive    string `json:"archive"`
	ArchiveKey string `json:"archive_key"`
}

// ReadJSON fills v from a file.
func ReadJSON(path string, v any) error {
	b, err := os.ReadFile(path)
	if err != nil {
		return fmt.Errorf("read %s: %w", path, err)
	}
	if err := json.Unmarshal(b, v); err != nil {
		return fmt.Errorf("read %s: %w", path, err)
	}
	return nil
}
