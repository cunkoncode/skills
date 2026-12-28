// Package settings reads settings.json.
package settings

import (
	"encoding/json"
	"os"
)

type Settings struct {
	Listen    string `json:"listen"`
	Gateway   string `json:"gateway"`
	AlarmMail string `json:"alarm_mail"`
}

func Load(path string) (Settings, error) {
	var s Settings
	data, err := os.ReadFile(path)
	if err != nil {
		return s, err
	}
	return s, json.Unmarshal(data, &s)
}
