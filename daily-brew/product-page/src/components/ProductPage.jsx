import { discountPercent } from '../utils/offer.js';
import Bottle from './Bottle.jsx';

const rupees = (value) => `₹${value.toLocaleString('en-IN')}`;

export default function ProductPage({ product }) {
  const off = discountPercent(product.price, product.mrp);
  return (
    <main>
      <section className="hero">
        <div className="stage">
          <Bottle color={product.color} label={product.shortName} note={product.note} />
        </div>
        <div>
          <h1>{product.name}</h1>
          <p className="tagline">{product.tagline}</p>
          <p className="pack">{product.pack}</p>
          <p className="price">
            <strong>{rupees(product.price)}</strong>
            {off > 0 && (
              <>
                <s aria-label={`MRP ${rupees(product.mrp)}`}>{rupees(product.mrp)}</s>
                <span className="badge">{off}% off</span>
              </>
            )}
          </p>
          <p className="fine">Inclusive of all taxes</p>
          <a className="cta" href="#details">See ingredients and serving</a>
        </div>
      </section>

      <section aria-label="Benefits" className="benefits">
        {product.benefits.map((b) => (
          <article key={b.title}>
            <h3>{b.title}</h3>
            <p>{b.text}</p>
          </article>
        ))}
      </section>

      <section id="details" className="split">
        <div>
          <h2>Ingredients</h2>
          <ul>{product.ingredients.map((i) => <li key={i}>{i}</li>)}</ul>
        </div>
        <div>
          <h2>How to serve</h2>
          <ol>{product.serving.map((s) => <li key={s}>{s}</li>)}</ol>
        </div>
      </section>

      <section className="faqs">
        <h2>Questions</h2>
        {product.faqs.map((f) => (
          <details key={f.q}>
            <summary>{f.q}</summary>
            <p>{f.a}</p>
          </details>
        ))}
      </section>

      <section>
        <h2>Customer reviews <small>(sample data)</small></h2>
        <div className="reviews">
          {product.reviews.map((r) => (
            <blockquote key={r.name}>
              <span className="stars" aria-label={`${r.rating} out of 5`}>
                {'★'.repeat(r.rating)}{'☆'.repeat(5 - r.rating)}
              </span>
              <p>{r.text}</p>
              <cite>{r.name}</cite>
            </blockquote>
          ))}
        </div>
      </section>
    </main>
  );
}
