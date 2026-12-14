// Dates are compared as YYYY-MM-DD strings in the offer's own time zone,
// so a visitor's device zone cannot show the banner early or late.
export function dateInZone(now, timeZone) {
  return new Intl.DateTimeFormat('en-CA', {
    timeZone, year: 'numeric', month: '2-digit', day: '2-digit',
  }).format(now);
}

// Both startDate and endDate are inclusive.
export function isOfferActive(offer, today = dateInZone(new Date(), offer.timeZone)) {
  return Boolean(offer.enabled) && today >= offer.startDate && today <= offer.endDate;
}

export function discountPercent(price, mrp) {
  return mrp > price ? Math.round(((mrp - price) / mrp) * 100) : 0;
}
