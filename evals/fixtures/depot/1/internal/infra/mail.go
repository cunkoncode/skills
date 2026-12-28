package infra

import (
	"encoding/json"
	"fmt"
	"os"
	"path/filepath"
	"strings"
	"text/template"

	"example.com/depot/internal/core"
)

// Outbox is a file that the mail relay empties.
type Outbox struct{ Path string }

// Put adds one mail.
func (o Outbox) Put(to, text string) error {
	b, err := json.Marshal(map[string]string{"to": to, "text": text})
	if err != nil {
		return err
	}
	if err := os.MkdirAll(filepath.Dir(o.Path), 0o755); err != nil {
		return err
	}
	f, err := os.OpenFile(o.Path, os.O_APPEND|os.O_CREATE|os.O_WRONLY, 0o644)
	if err != nil {
		return err
	}
	defer f.Close()
	_, err = f.Write(append(b, '\n'))
	return err
}

// Notice fills the template that each pick-up point can change.
type Notice struct{ Path string }

// Text returns the reminder for one parcel.
func (n Notice) Text(p core.Parcel) (string, error) {
	t, err := template.ParseFiles(n.Path)
	if err != nil {
		return "", fmt.Errorf("read the notice: %w", err)
	}
	var b strings.Builder
	if err := t.Execute(&b, p); err != nil {
		return "", fmt.Errorf("fill the notice: %w", err)
	}
	return b.String(), nil
}
