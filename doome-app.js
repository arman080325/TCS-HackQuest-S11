const statusUrl = '/api/status';

function countdownParts(target, now = Date.now()) {
  if (now >= target) return { months: 0, days: 0, hours: 0, minutes: 0, seconds: 0 };
  const current = new Date(Math.floor(now / 1000) * 1000);
  const end = new Date(target);
  function afterMonths(count) {
    const date = new Date(current);
    date.setUTCDate(1);
    date.setUTCMonth(date.getUTCMonth() + count);
    const lastDay = new Date(Date.UTC(date.getUTCFullYear(), date.getUTCMonth() + 1, 0)).getUTCDate();
    date.setUTCDate(Math.min(current.getUTCDate(), lastDay));
    return date.getTime();
  }
  let months = (end.getUTCFullYear() - current.getUTCFullYear()) * 12 + end.getUTCMonth() - current.getUTCMonth();
  if (afterMonths(months) > target) months -= 1;
  const remaining = Math.max(0, Math.ceil((target - afterMonths(months)) / 1000));
  return {
    months,
    days: Math.floor(remaining / 86400),
    hours: Math.floor((remaining % 86400) / 3600),
    minutes: Math.floor((remaining % 3600) / 60),
    seconds: remaining % 60,
  };
}

async function loadCountdown() {
  try {
    const response = await fetch(statusUrl, {
      headers: { Accept: 'application/json' },
    });
    if (!response.ok) throw new Error('Status request failed');
    const data = await response.json();
    const target = Date.parse(data.target_at);
    if (!Number.isFinite(target)) throw new Error('Invalid target time');

    let released = typeof data.transmission === 'string';
    let checking = false;

    async function checkRelease() {
      if (released || checking) return;
      checking = true;
      try {
        const update = await fetch(statusUrl, {
          headers: { Accept: 'application/json' },
        });
        if (!update.ok) return;
        const fresh = await update.json();
        if (typeof fresh.transmission === 'string') {
          released = true;
        }
      } catch {
      } finally {
        checking = false;
      }
    }

    const countdown = document.getElementById('countdown');
    const values = Object.fromEntries(
      [...countdown.querySelectorAll('[data-unit]')].map((element) => [element.dataset.unit, element])
    );
    function tick() {
      const now = Date.now();
      const parts = countdownParts(target, now);
      for (const [unit, value] of Object.entries(parts)) {
        values[unit].textContent = String(value).padStart(2, '0');
      }
      countdown.setAttribute('aria-label', Object.entries(parts).map(([unit, value]) => `${value} ${unit}`).join(', ') + ' remaining');
      if (now >= target) checkRelease();
    }
    tick();
    setInterval(tick, 1000);
  } catch {
    const countdown = document.getElementById('countdown');
    countdown.textContent = 'Unavailable';
    countdown.classList.add('is-unavailable');
    countdown.setAttribute('aria-label', 'Countdown unavailable');
    document.getElementById('status-note').textContent =
      'Status could not be loaded. Reload the page to try again.';
  }
}

void loadCountdown();

