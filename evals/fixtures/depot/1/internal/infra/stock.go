package infra

import (
	"encoding/csv"
	"fmt"
	"io"
	"strconv"

	"example.com/depot/internal/core"
)

// WriteStock writes the parcels as a table, one line for each, with the names of the columns on top.
func WriteStock(w io.Writer, parcels []core.Parcel) error {
	c := csv.NewWriter(w)
	c.Comma = ';'
	if err := c.Write([]string{"code", "customer", "shelf", "status", "received", "euros"}); err != nil {
		return err
	}
	for _, p := range parcels {
		euros := fmt.Sprintf("%d.%02d", p.Cents/100, p.Cents%100)
		if err := c.Write([]string{p.Code, p.Customer, p.Shelf, string(p.Status), strconv.FormatInt(p.ReceivedAt.Unix(), 10), euros}); err != nil {
			return err
		}
	}
	c.Flush()
	return c.Error()
}
