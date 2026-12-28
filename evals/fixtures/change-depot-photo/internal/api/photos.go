package api

import (
	"bytes"
	"io"
	"log"
	"net/http"
	"os"
	"path/filepath"

	"golang.org/x/text/language"

	"example.com/depot/internal/core"
)

// Photos keeps the pictures of damaged parcels, and a copy in the archive of the head office.
type Photos struct {
	Dir     string
	Archive string
	Key     string
}

const maxPhoto = 5 << 20

var damaged = map[language.Tag]string{
	language.English:    "damaged on arrival",
	language.Vietnamese: "hư hỏng khi nhận",
}

var languages = language.NewMatcher([]language.Tag{language.English, language.Vietnamese})

func (s *Server) putPhoto(w http.ResponseWriter, r *http.Request, _ Caller) {
	code := r.PathValue("code")
	if _, err := s.Depot.Get(code); err != nil {
		failWith(w, err)
		return
	}
	b, err := io.ReadAll(http.MaxBytesReader(w, r.Body, maxPhoto))
	if err != nil {
		fail(w, http.StatusRequestEntityTooLarge, "the photo is too large")
		return
	}
	if err := os.WriteFile(filepath.Join(s.Photos.Dir, code+".jpg"), b, 0o600); err != nil {
		failWith(w, err)
		return
	}
	go s.Photos.archive(code, b)
	reply(w, http.StatusCreated, map[string]string{"code": code})
}

func (s *Server) getPhoto(w http.ResponseWriter, r *http.Request, _ Caller) {
	p, err := s.Depot.Get(r.PathValue("code"))
	if err != nil {
		failWith(w, err)
		return
	}
	b, err := os.ReadFile(filepath.Join(s.Photos.Dir, p.Code+".jpg"))
	if err != nil {
		failWith(w, core.ErrUnknown)
		return
	}
	want, _, _ := language.ParseAcceptLanguage(r.Header.Get("Accept-Language"))
	tag, _, _ := languages.Match(want...)
	base, _ := tag.Base()
	w.Header().Set("Content-Type", "image/jpeg")
	w.Header().Set("X-Caption", damaged[language.Make(base.String())])
	if _, err := w.Write(b); err != nil {
		log.Printf("photo %s: %v", p.Code, err)
	}
}

func (p Photos) archive(code string, b []byte) {
	r, err := http.NewRequest(http.MethodPut, p.Archive+"/"+code, bytes.NewReader(b))
	if err != nil {
		log.Printf("archive %s: %v", code, err)
		return
	}
	r.Header.Set("X-Api-Key", p.Key)
	a, err := http.DefaultClient.Do(r)
	if err != nil {
		log.Printf("archive %s: %v", code, err)
		return
	}
	a.Body.Close()
}
