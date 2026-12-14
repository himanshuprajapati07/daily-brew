import { useEffect, useState } from 'react';
import classic from './data/classic.json';
import hazelnut from './data/hazelnut.json';
import offer from './data/offer.json';
import OfferBanner from './components/OfferBanner.jsx';
import ProductPage from './components/ProductPage.jsx';

const products = [classic, hazelnut];

const productFromUrl = () => {
  const id = new URLSearchParams(window.location.search).get('product');
  return products.find((p) => p.id === id) ?? classic;
};

export default function App() {
  const [product, setProduct] = useState(productFromUrl);

  useEffect(() => {
    document.title = product.name;
  }, [product]);

  useEffect(() => {
    const onPop = () => setProduct(productFromUrl());
    window.addEventListener('popstate', onPop);
    return () => window.removeEventListener('popstate', onPop);
  }, []);

  function select(next) {
    const url = new URL(window.location.href);
    url.searchParams.set('product', next.id);
    window.history.pushState({}, '', url);
    setProduct(next);
  }

  // ?date=YYYY-MM-DD previews the banner on another day.
  const previewDate = new URLSearchParams(window.location.search).get('date') || undefined;

  return (
    <>
      <OfferBanner offer={offer} today={previewDate} />
      <header className="site-header">
        <span className="logo">Daily Brew</span>
        <nav aria-label="Products">
          {products.map((p) => (
            <button key={p.id} type="button" aria-pressed={p.id === product.id} onClick={() => select(p)}>
              {p.shortName}
            </button>
          ))}
        </nav>
      </header>
      <ProductPage key={product.id} product={product} />
      <footer>Daily Brew is a demo brand built for an assignment. Reviews shown are sample content.</footer>
    </>
  );
}
