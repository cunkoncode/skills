package main

import (
	"fmt"
	"os"

	"example.com/gosync/internal/copier"
)

func main() {
	if len(os.Args) != 3 {
		fmt.Fprintln(os.Stderr, "usage: gosync FROM TO")
		os.Exit(2)
	}
	n, err := copier.CopyNew(os.Args[1], os.Args[2])
	if err != nil {
		fmt.Fprintln(os.Stderr, "gosync:", err)
		os.Exit(1)
	}
	fmt.Println(n, "files copied")
}
