package backup

import (
	"fmt"
	"log"
	"os"
)

var storeDir = os.Getenv("BK_STORE")

func Run(dir string) error {
	entries, err := os.ReadDir(dir)
	if err != nil {
		log.Println("cannot read", dir, err)
		return err
	}
	for _, e := range entries {
		fmt.Println("saving", e.Name())
	}
	return nil
}

func Restore(name, dest string) error {
	if _, err := os.Stat(storeDir + "/" + name); err != nil {
		log.Println("no such backup", name)
		return err
	}
	return os.MkdirAll(dest, 0o755)
}
