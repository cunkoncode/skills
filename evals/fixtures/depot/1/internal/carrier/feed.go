package carrier

import (
	"fmt"
	"os"
	"strings"
	"time"

	"example.com/depot/internal/core"
)

var Dir = "out/carrier"
var last = map[string]string{}

func pad(s string, n int) string {
	if len(s) > n {
		return s[:n]
	}
	return s + strings.Repeat(" ", n-len(s))
}

func WriteFeed(ps []core.Parcel, who string) string {
	os.MkdirAll(Dir, 0755)
	name := Dir + "/" + who + "-" + time.Now().Format("20060102-1504") + ".txt"
	f, _ := os.Create(name)
	n := 0
	for _, p := range ps {
		st := ""
		if p.Status == "received" || p.Status == "shelved" {
			st = "IN"
		} else if p.Status == "collected" {
			st = "OK"
		} else if p.Status == "returned" {
			st = "RT"
		} else {
			st = "??"
		}
		if last[p.Code] == st {
			continue
		}
		last[p.Code] = st
		if p.Status == "received" || p.Status == "shelved" {
			f.WriteString(pad(p.Code, 14) + st + pad(p.ReceivedAt.Format("20060102"), 8) + fmt.Sprintf("%06d", p.Grams) + "\n")
		} else {
			f.WriteString(pad(p.Code, 14) + st + pad(time.Now().Format("20060102"), 8) + fmt.Sprintf("%06d", p.Grams) + "\n")
		}
		n++
	}
	f.WriteString("END" + fmt.Sprintf("%06d", n) + "\n")
	f.Close()
	return name
}

func ReadAck(who string, day string) map[string]bool {
	b, _ := os.ReadFile(Dir + "/ack/" + who + "-" + day + ".txt")
	res := map[string]bool{}
	for _, l := range strings.Split(string(b), "\n") {
		if len(l) > 15 {
			res[strings.TrimSpace(l[:14])] = l[14] == 'A'
		}
	}
	return res
}
