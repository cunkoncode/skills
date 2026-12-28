package core

import "fmt"

// Money is an amount in cents.
type Money int

// String writes the amount in euros, such as 1.50.
func (m Money) String() string {
	return fmt.Sprintf("%d.%02d", int(m)/100, int(m)%100)
}
