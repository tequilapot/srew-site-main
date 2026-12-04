import { sign } from 'node:crypto';

const PLAYBACK_ID = 'PuSOQc6ZM7G5zSmzMOzeFhyanPAnUCyrvl3w3RHnxVk';
const KEY_ID = 'sJ41zOs01E7QBk9WyAPx02RkJthXKzV3PKVKNcfkHrob8';
const SITE_ORIGINS = ['https://www.srewprojects.com', 'https://srewprojects.com'];
const encode = (value) => Buffer.from(JSON.stringify(value)).toString('base64url');

export default function handler(req, res) {
  res.setHeader('Cache-Control', 'private, no-store');
  res.setHeader('Cross-Origin-Resource-Policy', 'same-origin');
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'POST');
    return res.status(405).end();
  }
  const allowed = [...SITE_ORIGINS];
  if (process.env.VERCEL_ENV === 'preview' && process.env.VERCEL_URL) {
    allowed.push('https://' + process.env.VERCEL_URL);
  }
  if (req.headers['sec-fetch-site'] !== 'same-origin' ||
      !allowed.includes(req.headers.origin) ||
      req.headers['x-srew-video'] !== 'home') {
    return res.status(403).end();
  }
  const secret = process.env.SREW_MUX_SIGNING_PRIVATE_KEY?.trim();
  if (!secret) return res.status(503).end();

  try {
    const key = secret.startsWith('-----BEGIN')
      ? secret.replaceAll('\\n', '\n')
      : Buffer.from(secret, 'base64').toString('utf8');
    const exp = Math.floor(Date.now() / 1000) + 5 * 60;
    const unsigned = encode({ alg: 'RS256', typ: 'JWT', kid: KEY_ID }) + '.' +
      encode({ sub: PLAYBACK_ID, aud: 'v', exp, kid: KEY_ID });
    const token = unsigned + '.' +
      sign('RSA-SHA256', Buffer.from(unsigned), key).toString('base64url');
    return res.status(200).json({
      playbackUrl: 'https://stream.mux.com/' + PLAYBACK_ID + '.m3u8?token=' + token,
      expiresAt: exp,
    });
  } catch {
    return res.status(503).end();
  }
}
