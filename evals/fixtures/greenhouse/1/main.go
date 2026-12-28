package main

import (
	"context"
	"log"
	"net/http"
	"os"

	"example.com/greenhouse/internal/api"
	"example.com/greenhouse/internal/poll"
	"example.com/greenhouse/internal/sensor"
	"example.com/greenhouse/internal/settings"
)

func main() {
	if len(os.Args) != 2 {
		log.Fatal("usage: greenhouse settings.json")
	}
	set, err := settings.Load(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	store := sensor.NewStore()
	poller := poll.Poller{Store: store, Gateway: set.Gateway, Alarm: func(text string) {
		log.Printf("alarm to %s: %s", set.AlarmMail, text)
	}}
	go poller.Run(context.Background())
	log.Fatal(http.ListenAndServe(set.Listen, api.Routes(store, poller)))
}
