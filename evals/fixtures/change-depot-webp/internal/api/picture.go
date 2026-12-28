package api

import (
	"net/http"

	"example.com/depot/internal/core"
	"golang.org/x/image/webp"
)

const maxPicture = 5 << 20

// picture tells the owner of a parcel whether the claim form can use a picture.
func (s *Server) picture(w http.ResponseWriter, r *http.Request, who Caller) {
	p, err := s.Depot.Get(r.PathValue("code"))
	if err == nil && !who.Staff && p.Customer != who.Name {
		err = core.ErrUnknown
	}
	if err != nil {
		failWith(w, err)
		return
	}
	img, err := webp.Decode(http.MaxBytesReader(w, r.Body, maxPicture))
	if err != nil {
		fail(w, http.StatusBadRequest, "the picture is not a readable WEBP file")
		return
	}
	size := img.Bounds().Size()
	reply(w, http.StatusOK, map[string]int{"width": size.X, "height": size.Y})
}
