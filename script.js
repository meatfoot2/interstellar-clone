const canvas = document.getElementById('starfield');
const ctx = canvas.getContext('2d');

const STAR_COUNT = 160;
const stars = [];

const form = document.getElementById('proxyForm');
const addressInput = document.getElementById('addressInput');
const resultText = document.getElementById('resultText');
const openBlankButton = document.getElementById('openBlank');
const copyURLButton = document.getElementById('copyURL');
const cloakToggle = document.getElementById('cloakToggle');

const gamesGrid = document.getElementById('gamesGrid');
const gamesCount = document.getElementById('gamesCount');
const gamesSearch = document.getElementById('gamesSearch');
const loadMoreGamesButton = document.getElementById('loadMoreGames');

const PAGE_SIZE = 120;

const REAL_GAMES = [
  { name: 'Subway Surfers', genre: 'Runner', source: 'Poki', url: 'https://poki.com/en/g/subway-surfers' },
  { name: 'Temple Run 2', genre: 'Runner', source: 'Poki', url: 'https://poki.com/en/g/temple-run-2' },
  { name: 'Stickman Hook', genre: 'Skill', source: 'Poki', url: 'https://poki.com/en/g/stickman-hook' },
  { name: 'Moto X3M', genre: 'Racing', source: 'Poki', url: 'https://poki.com/en/g/moto-x3m' },
  { name: 'Drive Mad', genre: 'Driving', source: 'Poki', url: 'https://poki.com/en/g/drive-mad' },
  { name: 'Basketball Stars', genre: 'Sports', source: 'Poki', url: 'https://poki.com/en/g/basketball-stars' },
  { name: 'Venge.io', genre: 'FPS', source: 'Poki', url: 'https://poki.com/en/g/venge-io' },
  { name: 'Bloxd.io', genre: 'Adventure', source: 'Poki', url: 'https://poki.com/en/g/bloxd-io' },
  { name: 'Brain Test: Tricky Puzzles', genre: 'Puzzle', source: 'Poki', url: 'https://poki.com/en/g/brain-test-tricky-puzzles' },
  { name: 'Who Is?', genre: 'Puzzle', source: 'Poki', url: 'https://poki.com/en/g/who-is' },
  { name: 'Murder', genre: 'Arcade', source: 'Poki', url: 'https://poki.com/en/g/murder' },
  { name: 'Idle Digging Tycoon', genre: 'Idle', source: 'Poki', url: 'https://poki.com/en/g/idle-digging-tycoon' },
  { name: 'Papa’s Pizzeria', genre: 'Simulation', source: 'Poki', url: 'https://poki.com/en/g/papas-pizzeria' },
  { name: 'Papa’s Burgeria', genre: 'Simulation', source: 'Poki', url: 'https://poki.com/en/g/papas-burgeria' },
  { name: '2048', genre: 'Puzzle', source: 'Poki', url: 'https://poki.com/en/g/2048' },
  { name: 'Master Chess', genre: 'Board', source: 'Poki', url: 'https://poki.com/en/g/master-chess' },
  { name: 'Bad Ice-Cream', genre: 'Arcade', source: 'Poki', url: 'https://poki.com/en/g/bad-ice-cream' },
  { name: 'Bad Ice-Cream 2', genre: 'Arcade', source: 'Poki', url: 'https://poki.com/en/g/bad-ice-cream-2' },
  { name: 'Bad Ice-Cream 3', genre: 'Arcade', source: 'Poki', url: 'https://poki.com/en/g/bad-ice-cream-3' },
  { name: 'Sushi Party', genre: 'Arcade', source: 'Poki', url: 'https://poki.com/en/g/sushi-party' },
  { name: 'Shell Shockers', genre: 'FPS', source: 'CrazyGames', url: 'https://www.crazygames.com/game/shellshockersio' },
  { name: 'Krunker', genre: 'FPS', source: 'CrazyGames', url: 'https://www.crazygames.com/game/krunker-io' },
  { name: 'Bullet Force', genre: 'FPS', source: 'CrazyGames', url: 'https://www.crazygames.com/game/bullet-force-multiplayer' },
  { name: 'Time Shooter 2', genre: 'FPS', source: 'CrazyGames', url: 'https://www.crazygames.com/game/time-shooter-2' },
  { name: 'Time Shooter 3: SWAT', genre: 'FPS', source: 'CrazyGames', url: 'https://www.crazygames.com/game/time-shooter-3-swat' },
  { name: 'Deadshot.io', genre: 'FPS', source: 'CrazyGames', url: 'https://www.crazygames.com/game/deadshot-io' },
  { name: 'Mini Royale: Nations', genre: 'FPS', source: 'CrazyGames', url: 'https://www.crazygames.com/game/mini-royale-nations' },
  { name: 'Smash Karts', genre: 'Kart', source: 'CrazyGames', url: 'https://www.crazygames.com/game/smash-karts' },
  { name: 'Rocket Bot Royale', genre: 'Battle', source: 'CrazyGames', url: 'https://www.crazygames.com/game/rocket-bot-royale' },
  { name: 'BuildNow GG', genre: 'Action', source: 'CrazyGames', url: 'https://www.crazygames.com/game/buildnow-gg' },
  { name: 'Snake.io', genre: 'Arcade', source: 'CrazyGames', url: 'https://www.crazygames.com/game/snake-io' },
  { name: 'Agar.io', genre: 'Arcade', source: 'CrazyGames', url: 'https://www.crazygames.com/game/agario' },
  { name: 'Paper.io 2', genre: 'Arcade', source: 'CrazyGames', url: 'https://www.crazygames.com/game/paper-io-2' },
  { name: 'Little Alchemy 2', genre: 'Puzzle', source: 'CrazyGames', url: 'https://www.crazygames.com/game/little-alchemy-2' },
  { name: 'House of Hazards', genre: 'Party', source: 'CrazyGames', url: 'https://www.crazygames.com/game/house-of-hazards' },
  { name: 'Rooftop Snipers', genre: 'Party', source: 'CrazyGames', url: 'https://www.crazygames.com/game/rooftop-snipers' },
  { name: 'Drift Hunters', genre: 'Racing', source: 'CrazyGames', url: 'https://www.crazygames.com/game/drift-hunters' },
  { name: 'Madalin Stunt Cars 2', genre: 'Driving', source: 'CrazyGames', url: 'https://www.crazygames.com/game/madalin-stunt-cars-2' },
  { name: 'Soccer Random', genre: 'Sports', source: 'CrazyGames', url: 'https://www.crazygames.com/game/soccer-random' },
  { name: 'Basket Random', genre: 'Sports', source: 'CrazyGames', url: 'https://www.crazygames.com/game/basket-random' },
  { name: 'OvO', genre: 'Platformer', source: 'CrazyGames', url: 'https://www.crazygames.com/game/ovo' },
  { name: 'Tag', genre: 'Platformer', source: 'CrazyGames', url: 'https://www.crazygames.com/game/tag' },
  { name: 'Fireboy and Watergirl 1', genre: 'Puzzle', source: 'CrazyGames', url: 'https://www.crazygames.com/game/fireboy-and-watergirl-1-forest-temple' },
  { name: 'Fireboy and Watergirl 2', genre: 'Puzzle', source: 'CrazyGames', url: 'https://www.crazygames.com/game/fireboy-and-watergirl-2-light-temple' },
  { name: 'Fireboy and Watergirl 3', genre: 'Puzzle', source: 'CrazyGames', url: 'https://www.crazygames.com/game/fireboy-and-watergirl-3-ice-temple' },
  { name: 'Funny Shooter 2', genre: 'Shooter', source: 'CrazyGames', url: 'https://www.crazygames.com/game/funny-shooter-2' },
  { name: 'Getaway Shootout', genre: 'Action', source: 'CrazyGames', url: 'https://www.crazygames.com/game/getaway-shootout' },
  { name: 'Doodle Road', genre: 'Skill', source: 'CrazyGames', url: 'https://www.crazygames.com/game/doodle-road' },
  { name: 'Hexanaut.io', genre: 'Arcade', source: 'CrazyGames', url: 'https://www.crazygames.com/game/hexanautio' },
  { name: 'Sky Riders', genre: 'Driving', source: 'CrazyGames', url: 'https://www.crazygames.com/game/sky-riders' },
  { name: 'Parking Fury 3D', genre: 'Driving', source: 'CrazyGames', url: 'https://www.crazygames.com/game/parking-fury-3d' },
  { name: 'Ragdoll Archers', genre: 'Action', source: 'CrazyGames', url: 'https://www.crazygames.com/game/ragdoll-archers' },
  { name: 'City Car Driving: Stunt Master', genre: 'Driving', source: 'CrazyGames', url: 'https://www.crazygames.com/game/city-car-driving-stunt-master' },
  { name: '8 Ball Billiards Classic', genre: 'Sports', source: 'CrazyGames', url: 'https://www.crazygames.com/game/8-ball-billiards-classic' },
  { name: 'Basketball.io', genre: 'Sports', source: 'CrazyGames', url: 'https://www.crazygames.com/game/basketballio' },
  { name: 'Lords of Gomoku', genre: 'Board', source: 'CrazyGames', url: 'https://www.crazygames.com/game/lords-of-gomoku' },
];

let allGames = [];
let filteredGames = [];
let visibleGames = PAGE_SIZE;
let lastGeneratedURL = '';
let cloaked = false;

function fitCanvas() {
  canvas.width = window.innerWidth;
  canvas.height = window.innerHeight;
}

function seedStars() {
  stars.length = 0;
  for (let i = 0; i < STAR_COUNT; i += 1) {
    stars.push({
      x: Math.random() * canvas.width,
      y: Math.random() * canvas.height,
      r: Math.random() * 1.5,
      v: 0.15 + Math.random() * 0.3,
      a: 0.2 + Math.random() * 0.8,
    });
  }
}

function animateStars() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);

  for (const s of stars) {
    ctx.beginPath();
    ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
    ctx.fillStyle = `rgba(255,255,255,${s.a})`;
    ctx.fill();

    s.y += s.v;
    if (s.y > canvas.height + 3) {
      s.y = -3;
      s.x = Math.random() * canvas.width;
    }
  }

  requestAnimationFrame(animateStars);
}

function toProxyURL(input) {
  const raw = input.trim();
  if (!raw) return '';

  if (/^https?:\/\//i.test(raw)) {
    return `/service/${btoa(raw)}`;
  }

  if (/^[\w.-]+\.[a-z]{2,}/i.test(raw)) {
    return `/service/${btoa(`https://${raw}`)}`;
  }

  const query = encodeURIComponent(raw);
  return `/service/${btoa(`https://www.google.com/search?q=${query}`)}`;
}

function setResult(message) {
  resultText.textContent = message;
}

function createGamesLibrary() {
  const unique = new Map();
  for (const game of REAL_GAMES) {
    const key = `${game.source}:${game.name}`.toLowerCase();
    if (!unique.has(key)) {
      unique.set(key, game);
    }
  }
  return Array.from(unique.values());
}

function renderGames() {
  const visible = filteredGames.slice(0, visibleGames);

  if (!visible.length) {
    gamesGrid.innerHTML = '<p class="muted">No games found for that search.</p>';
    gamesCount.textContent = '0 games';
    loadMoreGamesButton.style.display = 'none';
    return;
  }

  gamesGrid.innerHTML = visible
    .map((game) => `
      <article class="game-card">
        <h3>${game.name}</h3>
        <p class="game-meta">${game.source} • ${game.genre}</p>
        <button class="play-btn" type="button" data-game-url="${game.url}">Play via Proxy</button>
      </article>
    `)
    .join('');

  gamesCount.textContent = `${filteredGames.length} games`;
  loadMoreGamesButton.style.display = visible.length < filteredGames.length ? 'inline-flex' : 'none';
}

function filterGames(term) {
  const value = term.trim().toLowerCase();
  visibleGames = PAGE_SIZE;

  if (!value) {
    filteredGames = [...allGames];
  } else {
    filteredGames = allGames.filter((game) => {
      return (
        game.name.toLowerCase().includes(value)
        || game.genre.toLowerCase().includes(value)
        || game.source.toLowerCase().includes(value)
      );
    });
  }

  renderGames();
}

form.addEventListener('submit', (event) => {
  event.preventDefault();
  lastGeneratedURL = toProxyURL(addressInput.value);

  if (!lastGeneratedURL) {
    setResult('Enter a URL or search term first.');
    return;
  }

  setResult(`Launching: ${lastGeneratedURL}`);
  window.location.href = lastGeneratedURL;
});

openBlankButton.addEventListener('click', () => {
  if (!lastGeneratedURL) {
    setResult('Generate a URL first, then open about:blank mode.');
    return;
  }

  const popup = window.open('about:blank', '_blank');
  if (!popup) {
    setResult('Popup blocked by browser. Allow popups and try again.');
    return;
  }

  popup.document.write(`<title>Loading...</title><iframe src="${lastGeneratedURL}" style="position:fixed;inset:0;border:0;width:100%;height:100%"></iframe>`);
  popup.document.close();
  setResult('Opened in about:blank mode. Some game hosts may block embedding; use Launch to open directly in proxy.');
});

copyURLButton.addEventListener('click', async () => {
  if (!lastGeneratedURL) {
    setResult('Generate a URL first to copy it.');
    return;
  }

  try {
    await navigator.clipboard.writeText(lastGeneratedURL);
    setResult('Proxy URL copied to clipboard.');
  } catch {
    setResult(`Copy failed. Manual URL: ${lastGeneratedURL}`);
  }
});

cloakToggle.addEventListener('click', () => {
  cloaked = !cloaked;
  if (cloaked) {
    document.title = 'Google';
    cloakToggle.textContent = 'Tab Cloak: On';
    cloakToggle.setAttribute('aria-pressed', 'true');
    setResult('Tab cloak enabled.');
    return;
  }

  document.title = 'Interstellar Proxy UI';
  cloakToggle.textContent = 'Tab Cloak: Off';
  cloakToggle.setAttribute('aria-pressed', 'false');
  setResult('Tab cloak disabled.');
});

for (const button of document.querySelectorAll('.link-pill')) {
  button.addEventListener('click', () => {
    addressInput.value = button.dataset.target || '';
    addressInput.focus();
    setResult(`Selected quick link: ${addressInput.value}`);
  });
}

gamesSearch.addEventListener('input', () => {
  filterGames(gamesSearch.value);
});

loadMoreGamesButton.addEventListener('click', () => {
  visibleGames += PAGE_SIZE;
  renderGames();
});

gamesGrid.addEventListener('click', (event) => {
  const target = event.target;
  if (!(target instanceof HTMLElement)) {
    return;
  }

  const gameURL = target.dataset.gameUrl;
  if (!gameURL) {
    return;
  }

  addressInput.value = gameURL;
  lastGeneratedURL = toProxyURL(gameURL);
  setResult(`Game selected. Click Launch to open: ${lastGeneratedURL}`);
});

window.addEventListener('resize', () => {
  fitCanvas();
  seedStars();
});

allGames = createGamesLibrary();
filteredGames = [...allGames];
renderGames();

fitCanvas();
seedStars();
animateStars();
