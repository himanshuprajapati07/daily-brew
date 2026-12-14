export default function Bottle({ color, label, note }) {
  return (
    <svg className="bottle" viewBox="0 0 200 420" role="img" aria-label={`${label} cold brew bottle`}>
      <ellipse cx="100" cy="404" rx="70" ry="10" fill="#000" opacity=".12" />
      <rect x="74" y="14" width="52" height="34" rx="6" fill="#1f140e" />
      <path d="M78 48h44v40c0 22 36 34 36 74v212c0 14-10 24-24 24H66c-14 0-24-10-24-24V162c0-40 36-52 36-74z" fill={color} />
      <rect x="54" y="170" width="10" height="200" rx="5" fill="#fff" opacity=".16" />
      <rect x="42" y="200" width="116" height="130" fill="#f6efe4" />
      <g textAnchor="middle" fill="#2a1a10">
        <text x="100" y="232" fontSize="13" letterSpacing="3">DAILY BREW</text>
        <text x="100" y="270" fontSize="22" fontFamily="Georgia, serif">{label}</text>
        <text x="100" y="292" fontSize="12">Cold Brew</text>
        <text x="100" y="316" fontSize="10">{note} · 200 ml</text>
      </g>
    </svg>
  );
}
