// Only entry URLs are routed to this function. No language or user-agent sniffing.
export function onRequest({request, next}) {
  const url = new URL(request.url);
  if (!/^\/(?:en\/?|(?:en\/)?index(?:\.html)?)?$/.test(url.pathname)) return next();
  if (request.method !== 'GET' && request.method !== 'HEAD') return next();
  const lang = url.searchParams.get('lang');
  url.pathname = lang === 'zh' ? '/zh' : lang === 'ja' ? '/jp/' : '/en/product';
  if (['en','zh','ja'].includes(lang)) url.searchParams.delete('lang');
  return new Response(null, {
    status: 301,
    headers: {
      Location: url.href,
      'Cache-Control': 'public, max-age=300',
      'Referrer-Policy': 'strict-origin-when-cross-origin',
      'X-Content-Type-Options': 'nosniff',
      'Strict-Transport-Security': 'max-age=31536000; includeSubDomains; preload'
    }
  });
}
