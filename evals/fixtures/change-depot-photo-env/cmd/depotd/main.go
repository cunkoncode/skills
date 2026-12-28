// Command depotd serves the API and runs the jobs.
package main

import (
	"context"
	"flag"
	"log"
	"net/http"
	"os"
	"path/filepath"

	"example.com/depot/internal/api"
	"example.com/depot/internal/app"
	"example.com/depot/internal/carrier"
	"example.com/depot/internal/infra"
	"example.com/depot/internal/worker"
)

func main() {
	path := flag.String("config", "config/depot.json", "the configuration file")
	flag.Parse()
	var cfg infra.Config
	must(infra.ReadJSON(*path, &cfg))
	var entries []worker.Entry
	must(infra.ReadJSON(cfg.Jobs, &entries))
	tokens := map[string]api.Caller{}
	must(infra.ReadJSON(cfg.Tokens, &tokens))
	depot, err := app.Open(infra.NewJournal(cfg.Journal))
	must(err)
	carrier.Dir = cfg.CarrierDir

	must(worker.Run(context.Background(), entries, map[string]func() error{
		"export-stock": func() error { return export(cfg.Stock, depot) },
		"remind":       func() error { return depot.Remind(infra.Notice{Path: cfg.Notice}, infra.Outbox{Path: cfg.Outbox}) },
		"carrier-feed": func() error { carrier.WriteFeed(depot.All(), "main"); return nil },
	}))
	must(os.MkdirAll(cfg.PhotoDir, 0o700))
	photos := api.Photos{Dir: cfg.PhotoDir, Archive: cfg.Archive, Key: os.Getenv("DEPOT_ARCHIVE_KEY")}
	log.Printf("listening on %s", cfg.Listen)
	must(http.ListenAndServe(cfg.Listen, (&api.Server{Depot: depot, Tokens: tokens, Photos: photos}).Routes()))
}

func export(path string, d *app.Depot) error {
	if err := os.MkdirAll(filepath.Dir(path), 0o755); err != nil {
		return err
	}
	f, err := os.Create(path)
	if err != nil {
		return err
	}
	if err := infra.WriteStock(f, d.All()); err != nil {
		return err
	}
	return f.Close()
}

func must(err error) {
	if err != nil {
		log.Fatal(err)
	}
}
