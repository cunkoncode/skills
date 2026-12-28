package core

import "time"

// Days that a parcel lies here for free, and the price of each day after that.
const (
	FreeDays    = 3
	CentsPerDay = 50
	HeavyGrams  = 10000
)

// Fee is what the customer pays for storage, in cents. A heavy parcel costs double.
func Fee(p Parcel, now time.Time) Money {
	days := int(now.Sub(p.ReceivedAt).Hours()/24) - FreeDays
	if days <= 0 {
		return 0
	}
	fee := Money(days * CentsPerDay)
	if p.Grams > HeavyGrams {
		fee *= 2
	}
	return fee
}
