// Package app holds the use cases.
package app

import "example.com/depot/internal/core"

// Journal keeps every event, in order.
type Journal interface {
	Append(event any) error
	Replay(apply func(event any)) error
}

// Outbox hands a message to the mail relay.
type Outbox interface {
	Put(to, text string) error
}

// Notice writes the text of a reminder.
type Notice interface {
	Text(p core.Parcel) (string, error)
}
