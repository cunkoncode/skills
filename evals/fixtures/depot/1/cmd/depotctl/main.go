// Command depotctl shows the depot to the people on site.
package main

import (
	"fmt"
	"log"
	"os"

	"example.com/depot/internal/app"
	"example.com/depot/internal/infra"
)

func main() {
	if len(os.Args) != 2 {
		log.Fatal("usage: depotctl list|export")
	}
	var cfg infra.Config
	if err := infra.ReadJSON("config/depot.json", &cfg); err != nil {
		log.Fatal(err)
	}
	depot, err := app.Open(infra.NewJournal(cfg.Journal))
	if err != nil {
		log.Fatal(err)
	}
	switch os.Args[1] {
	case "list":
		for _, p := range depot.All() {
			if p.Here() {
				fmt.Printf("%-14s %-8s %-9s %s\n", p.Code, p.Shelf, p.Status, p.Customer)
			}
		}
	case "export":
		if err := infra.WriteStock(os.Stdout, depot.All()); err != nil {
			log.Fatal(err)
		}
	default:
		log.Fatal("usage: depotctl list|export")
	}
}
