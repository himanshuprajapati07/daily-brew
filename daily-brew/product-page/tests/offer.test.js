import test from 'node:test';
import assert from 'node:assert/strict';
import { dateInZone, discountPercent, isOfferActive } from '../src/utils/offer.js';

const offer = { enabled: true, startDate: '2026-12-01', endDate: '2026-12-31', timeZone: 'Asia/Kolkata' };

test('hidden before start and after end; visible on both boundary days', () => {
  assert.equal(isOfferActive(offer, '2026-11-30'), false);
  assert.equal(isOfferActive(offer, '2026-12-01'), true);
  assert.equal(isOfferActive(offer, '2026-12-31'), true);
  assert.equal(isOfferActive(offer, '2027-01-01'), false);
});

test('disabled offer is hidden', () => {
  assert.equal(isOfferActive({ ...offer, enabled: false }, '2026-12-10'), false);
});

test('date follows the offer time zone', () => {
  const instant = new Date('2026-11-30T19:00:00Z'); // 00:30 on 1 Dec in India
  assert.equal(dateInZone(instant, 'Asia/Kolkata'), '2026-12-01');
  assert.equal(dateInZone(instant, 'UTC'), '2026-11-30');
});

test('discount', () => {
  assert.equal(discountPercent(540, 600), 10);
  assert.equal(discountPercent(600, 600), 0);
});
