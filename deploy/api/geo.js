// GET /api/geo -> {"country":"SG"}
// Returns the visitor's country as Vercel sees it (the x-vercel-ip-country header), so site.js can offer
// the Singapore or Malaysia edition in a small banner. It never redirects and stores nothing.
module.exports = (req, res) => {
  const country = String(req.headers['x-vercel-ip-country'] || '').toUpperCase().slice(0, 2);
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'private, no-store');
  res.setHeader('X-Robots-Tag', 'noindex');
  res.status(200).end(JSON.stringify({ country }));
};
