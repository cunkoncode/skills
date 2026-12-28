package copier

import (
	"fmt"
	"io"
	"os"
	"path/filepath"
)

// CopyNew copies the files in from that are not in to yet.
func CopyNew(from, to string) (int, error) {
	entries, err := os.ReadDir(from)
	if err != nil {
		return 0, fmt.Errorf("read %s: %w", from, err)
	}
	n := 0
	for _, e := range entries {
		dst := filepath.Join(to, e.Name())
		if _, err := os.Stat(dst); err == nil || e.IsDir() {
			continue
		}
		if err := copyFile(filepath.Join(from, e.Name()), dst); err != nil {
			return n, err
		}
		n++
	}
	return n, nil
}

func copyFile(src, dst string) error {
	in, err := os.Open(src)
	if err != nil {
		return fmt.Errorf("open: %w", err)
	}
	defer in.Close()
	out, err := os.Create(dst)
	if err != nil {
		return fmt.Errorf("create: %w", err)
	}
	defer out.Close()
	_, err = io.Copy(out, in)
	return err
}
