package main

import (
	"fmt"
	"os"

	"example.com/bk/internal/backup"
)

func main() {
	if len(os.Args) < 3 {
		fmt.Println("usage: bk backup|restore ...")
		os.Exit(1)
	}
	switch os.Args[1] {
	case "backup":
		if err := backup.Run(os.Args[2]); err != nil {
			fmt.Println("error:", err)
			os.Exit(1)
		}
	case "restore":
		if len(os.Args) < 4 {
			fmt.Println("usage: bk restore <name> <dest>")
			os.Exit(1)
		}
		if err := backup.Restore(os.Args[2], os.Args[3]); err != nil {
			fmt.Println("error:", err)
			os.Exit(1)
		}
	default:
		fmt.Println("unknown command")
		os.Exit(1)
	}
}
