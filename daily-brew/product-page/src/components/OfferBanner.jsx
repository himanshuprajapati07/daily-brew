import { isOfferActive } from '../utils/offer.js';

export default function OfferBanner({ offer, today }) {
  if (!isOfferActive(offer, today)) return null;
  return (
    <aside className="offer" aria-label="Current offer">
      <strong>{offer.title}:</strong> {offer.message}
    </aside>
  );
}
