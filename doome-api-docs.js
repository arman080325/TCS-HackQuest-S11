const getToken = document.getElementById('get-token');
const tokenStatus = document.getElementById('token-status');
const tokenOutput = document.getElementById('token-output');
const copyToken = document.getElementById('copy-token');
const tryFeed = document.getElementById('try-feed');
const feedResponse = document.getElementById('feed-response');

let activeToken = '';
let busy = false;

async function fetchPublicToken() {
  if (busy) return false;
  busy = true;
  getToken.disabled = true;
  tokenStatus.textContent = 'Contacting the API…';
  try {
    const response = await fetch('/api/public-token', { headers: { Accept: 'application/json' } });
    if (!response.ok) throw new Error(`Token request failed (${response.status}).`);
    const result = await response.json();
    const expiresAt = Date.parse(result.expires_at);
    if (typeof result.token !== 'string' || !result.token || result.token_type !== 'Bearer' ||
        !Number.isFinite(expiresAt) || expiresAt <= Date.now()) {
      throw new Error('The API returned an incomplete token response.');
    }
    activeToken = result.token;
    tokenOutput.value = activeToken;
    copyToken.disabled = false;
    tryFeed.disabled = false;
    tokenStatus.textContent = 'Token ready. Copy it or try the public request below.';
    return true;
  } catch (error) {
    activeToken = '';
    tokenOutput.value = '';
    copyToken.disabled = true;
    tryFeed.disabled = true;
    tokenStatus.textContent = error.message || 'Could not reach the API. Try again.';
    return false;
  } finally {
    busy = false;
    getToken.disabled = false;
  }
}

getToken.addEventListener('click', fetchPublicToken);

copyToken.addEventListener('click', async () => {
  if (!activeToken) return;
  try {
    await navigator.clipboard.writeText(activeToken);
    tokenStatus.textContent = 'Token copied.';
  } catch {
    tokenOutput.focus();
    tokenOutput.select();
    tokenStatus.textContent = 'Select and copy the token shown above.';
  }
});

tryFeed.addEventListener('click', async () => {
  if (!activeToken) return;
  feedResponse.textContent = 'Loading…';
  try {
    const response = await fetch('/rest/v1/releases?select=filename,release_at', {
      headers: {
        apikey: 'sb_publishable_countdown_lab',
        Authorization: `Bearer ${activeToken}`,
        Accept: 'application/json',
      },
    });
    if (!response.ok) {
      feedResponse.textContent = `Public request failed (${response.status}).`;
      return;
    }
    feedResponse.textContent = JSON.stringify(await response.json(), null, 2);
  } catch {
    feedResponse.textContent = 'Could not reach the public feed.';
  }
});

