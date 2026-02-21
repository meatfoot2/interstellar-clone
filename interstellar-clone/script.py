from js import document, window, Math, btoa, encodeURIComponent, navigator
from pyodide.ffi import create_proxy

canvas = document.getElementById("starfield")
ctx = canvas.getContext("2d")

STAR_COUNT = 160
PAGE_SIZE = 120
stars = []

form = document.getElementById("proxyForm")
address_input = document.getElementById("addressInput")
result_text = document.getElementById("resultText")
open_blank_button = document.getElementById("openBlank")
copy_url_button = document.getElementById("copyURL")
cloak_toggle = document.getElementById("cloakToggle")

games_grid = document.getElementById("gamesGrid")
games_count = document.getElementById("gamesCount")
games_search = document.getElementById("gamesSearch")
load_more_games_button = document.getElementById("loadMoreGames")

REAL_GAMES = [
    {"name": "Subway Surfers", "genre": "Runner", "source": "Poki", "url": "https://poki.com/en/g/subway-surfers"},
    {"name": "Temple Run 2", "genre": "Runner", "source": "Poki", "url": "https://poki.com/en/g/temple-run-2"},
    {"name": "Stickman Hook", "genre": "Skill", "source": "Poki", "url": "https://poki.com/en/g/stickman-hook"},
    {"name": "Moto X3M", "genre": "Racing", "source": "Poki", "url": "https://poki.com/en/g/moto-x3m"},
    {"name": "Drive Mad", "genre": "Driving", "source": "Poki", "url": "https://poki.com/en/g/drive-mad"},
    {"name": "Basketball Stars", "genre": "Sports", "source": "Poki", "url": "https://poki.com/en/g/basketball-stars"},
    {"name": "Venge.io", "genre": "FPS", "source": "Poki", "url": "https://poki.com/en/g/venge-io"},
    {"name": "Bloxd.io", "genre": "Adventure", "source": "Poki", "url": "https://poki.com/en/g/bloxd-io"},
    {"name": "Brain Test: Tricky Puzzles", "genre": "Puzzle", "source": "Poki", "url": "https://poki.com/en/g/brain-test-tricky-puzzles"},
    {"name": "Who Is?", "genre": "Puzzle", "source": "Poki", "url": "https://poki.com/en/g/who-is"},
    {"name": "Murder", "genre": "Arcade", "source": "Poki", "url": "https://poki.com/en/g/murder"},
    {"name": "Idle Digging Tycoon", "genre": "Idle", "source": "Poki", "url": "https://poki.com/en/g/idle-digging-tycoon"},
    {"name": "Papa’s Pizzeria", "genre": "Simulation", "source": "Poki", "url": "https://poki.com/en/g/papas-pizzeria"},
    {"name": "Papa’s Burgeria", "genre": "Simulation", "source": "Poki", "url": "https://poki.com/en/g/papas-burgeria"},
    {"name": "2048", "genre": "Puzzle", "source": "Poki", "url": "https://poki.com/en/g/2048"},
    {"name": "Master Chess", "genre": "Board", "source": "Poki", "url": "https://poki.com/en/g/master-chess"},
    {"name": "Bad Ice-Cream", "genre": "Arcade", "source": "Poki", "url": "https://poki.com/en/g/bad-ice-cream"},
    {"name": "Bad Ice-Cream 2", "genre": "Arcade", "source": "Poki", "url": "https://poki.com/en/g/bad-ice-cream-2"},
    {"name": "Bad Ice-Cream 3", "genre": "Arcade", "source": "Poki", "url": "https://poki.com/en/g/bad-ice-cream-3"},
    {"name": "Sushi Party", "genre": "Arcade", "source": "Poki", "url": "https://poki.com/en/g/sushi-party"},
    {"name": "Shell Shockers", "genre": "FPS", "source": "CrazyGames", "url": "https://www.crazygames.com/game/shellshockersio"},
    {"name": "Krunker", "genre": "FPS", "source": "CrazyGames", "url": "https://www.crazygames.com/game/krunker-io"},
    {"name": "Bullet Force", "genre": "FPS", "source": "CrazyGames", "url": "https://www.crazygames.com/game/bullet-force-multiplayer"},
    {"name": "Time Shooter 2", "genre": "FPS", "source": "CrazyGames", "url": "https://www.crazygames.com/game/time-shooter-2"},
    {"name": "Time Shooter 3: SWAT", "genre": "FPS", "source": "CrazyGames", "url": "https://www.crazygames.com/game/time-shooter-3-swat"},
    {"name": "Deadshot.io", "genre": "FPS", "source": "CrazyGames", "url": "https://www.crazygames.com/game/deadshot-io"},
    {"name": "Mini Royale: Nations", "genre": "FPS", "source": "CrazyGames", "url": "https://www.crazygames.com/game/mini-royale-nations"},
    {"name": "Smash Karts", "genre": "Kart", "source": "CrazyGames", "url": "https://www.crazygames.com/game/smash-karts"},
    {"name": "Rocket Bot Royale", "genre": "Battle", "source": "CrazyGames", "url": "https://www.crazygames.com/game/rocket-bot-royale"},
    {"name": "BuildNow GG", "genre": "Action", "source": "CrazyGames", "url": "https://www.crazygames.com/game/buildnow-gg"},
    {"name": "Snake.io", "genre": "Arcade", "source": "CrazyGames", "url": "https://www.crazygames.com/game/snake-io"},
    {"name": "Agar.io", "genre": "Arcade", "source": "CrazyGames", "url": "https://www.crazygames.com/game/agario"},
    {"name": "Paper.io 2", "genre": "Arcade", "source": "CrazyGames", "url": "https://www.crazygames.com/game/paper-io-2"},
    {"name": "Little Alchemy 2", "genre": "Puzzle", "source": "CrazyGames", "url": "https://www.crazygames.com/game/little-alchemy-2"},
    {"name": "House of Hazards", "genre": "Party", "source": "CrazyGames", "url": "https://www.crazygames.com/game/house-of-hazards"},
    {"name": "Rooftop Snipers", "genre": "Party", "source": "CrazyGames", "url": "https://www.crazygames.com/game/rooftop-snipers"},
    {"name": "Drift Hunters", "genre": "Racing", "source": "CrazyGames", "url": "https://www.crazygames.com/game/drift-hunters"},
    {"name": "Madalin Stunt Cars 2", "genre": "Driving", "source": "CrazyGames", "url": "https://www.crazygames.com/game/madalin-stunt-cars-2"},
    {"name": "Soccer Random", "genre": "Sports", "source": "CrazyGames", "url": "https://www.crazygames.com/game/soccer-random"},
    {"name": "Basket Random", "genre": "Sports", "source": "CrazyGames", "url": "https://www.crazygames.com/game/basket-random"},
    {"name": "OvO", "genre": "Platformer", "source": "CrazyGames", "url": "https://www.crazygames.com/game/ovo"},
    {"name": "Tag", "genre": "Platformer", "source": "CrazyGames", "url": "https://www.crazygames.com/game/tag"},
    {"name": "Fireboy and Watergirl 1", "genre": "Puzzle", "source": "CrazyGames", "url": "https://www.crazygames.com/game/fireboy-and-watergirl-1-forest-temple"},
    {"name": "Fireboy and Watergirl 2", "genre": "Puzzle", "source": "CrazyGames", "url": "https://www.crazygames.com/game/fireboy-and-watergirl-2-light-temple"},
    {"name": "Fireboy and Watergirl 3", "genre": "Puzzle", "source": "CrazyGames", "url": "https://www.crazygames.com/game/fireboy-and-watergirl-3-ice-temple"},
    {"name": "Funny Shooter 2", "genre": "Shooter", "source": "CrazyGames", "url": "https://www.crazygames.com/game/funny-shooter-2"},
    {"name": "Getaway Shootout", "genre": "Action", "source": "CrazyGames", "url": "https://www.crazygames.com/game/getaway-shootout"},
    {"name": "Doodle Road", "genre": "Skill", "source": "CrazyGames", "url": "https://www.crazygames.com/game/doodle-road"},
    {"name": "Hexanaut.io", "genre": "Arcade", "source": "CrazyGames", "url": "https://www.crazygames.com/game/hexanautio"},
    {"name": "Sky Riders", "genre": "Driving", "source": "CrazyGames", "url": "https://www.crazygames.com/game/sky-riders"},
    {"name": "Parking Fury 3D", "genre": "Driving", "source": "CrazyGames", "url": "https://www.crazygames.com/game/parking-fury-3d"},
    {"name": "Ragdoll Archers", "genre": "Action", "source": "CrazyGames", "url": "https://www.crazygames.com/game/ragdoll-archers"},
    {"name": "City Car Driving: Stunt Master", "genre": "Driving", "source": "CrazyGames", "url": "https://www.crazygames.com/game/city-car-driving-stunt-master"},
    {"name": "8 Ball Billiards Classic", "genre": "Sports", "source": "CrazyGames", "url": "https://www.crazygames.com/game/8-ball-billiards-classic"},
    {"name": "Basketball.io", "genre": "Sports", "source": "CrazyGames", "url": "https://www.crazygames.com/game/basketballio"},
    {"name": "Lords of Gomoku", "genre": "Board", "source": "CrazyGames", "url": "https://www.crazygames.com/game/lords-of-gomoku"},
]

all_games = []
filtered_games = []
visible_games = PAGE_SIZE
last_generated_url = ""
cloaked = False


def fit_canvas(*_):
    canvas.width = window.innerWidth
    canvas.height = window.innerHeight


def seed_stars(*_):
    stars.clear()
    for _ in range(STAR_COUNT):
        stars.append({
            "x": Math.random() * canvas.width,
            "y": Math.random() * canvas.height,
            "r": Math.random() * 1.5,
            "v": 0.15 + Math.random() * 0.3,
            "a": 0.2 + Math.random() * 0.8,
        })


def animate_stars(*_):
    ctx.clearRect(0, 0, canvas.width, canvas.height)
    for star in stars:
        ctx.beginPath()
        ctx.arc(star["x"], star["y"], star["r"], 0, Math.PI * 2)
        ctx.fillStyle = f"rgba(255,255,255,{star['a']})"
        ctx.fill()

        star["y"] += star["v"]
        if star["y"] > canvas.height + 3:
            star["y"] = -3
            star["x"] = Math.random() * canvas.width

    window.requestAnimationFrame(animate_stars_proxy)


def to_proxy_url(value):
    raw = value.strip()
    if not raw:
        return ""

    if raw.lower().startswith("http://") or raw.lower().startswith("https://"):
        return f"/service/{btoa(raw)}"

    import re
    if re.match(r"^[\w.-]+\.[a-z]{2,}", raw, flags=re.I):
        return f"/service/{btoa(f'https://{raw}')}"

    query = encodeURIComponent(raw)
    return f"/service/{btoa(f'https://www.google.com/search?q={query}')}"


def set_result(message):
    result_text.textContent = message


def create_games_library():
    unique = {}
    for game in REAL_GAMES:
        key = f"{game['source']}:{game['name']}".lower()
        if key not in unique:
            unique[key] = game
    return list(unique.values())


def render_games():
    visible = filtered_games[:visible_games]

    if not visible:
        games_grid.innerHTML = '<p class="muted">No games found for that search.</p>'
        games_count.textContent = "0 games"
        load_more_games_button.style.display = "none"
        return

    cards = []
    for game in visible:
        cards.append(
            f"""
      <article class="game-card">
        <h3>{game['name']}</h3>
        <p class="game-meta">{game['source']} • {game['genre']}</p>
        <button class="play-btn" type="button" data-game-url="{game['url']}">Play via Proxy</button>
      </article>
            """
        )

    games_grid.innerHTML = "".join(cards)
    games_count.textContent = f"{len(filtered_games)} games"
    load_more_games_button.style.display = "inline-flex" if len(visible) < len(filtered_games) else "none"


def filter_games(term):
    global filtered_games, visible_games
    value = term.strip().lower()
    visible_games = PAGE_SIZE

    if not value:
        filtered_games = list(all_games)
    else:
        filtered_games = [
            game for game in all_games
            if value in game["name"].lower() or value in game["genre"].lower() or value in game["source"].lower()
        ]

    render_games()


def on_submit(event):
    global last_generated_url
    event.preventDefault()
    last_generated_url = to_proxy_url(address_input.value)

    if not last_generated_url:
        set_result("Enter a URL or search term first.")
        return

    set_result(f"Launching: {last_generated_url}")
    window.location.href = last_generated_url


def on_open_blank(_event):
    if not last_generated_url:
        set_result("Generate a URL first, then open about:blank mode.")
        return

    popup = window.open("about:blank", "_blank")
    if not popup:
        set_result("Popup blocked by browser. Allow popups and try again.")
        return

    popup.document.write(f'<title>Loading...</title><iframe src="{last_generated_url}" style="position:fixed;inset:0;border:0;width:100%;height:100%"></iframe>')
    popup.document.close()
    set_result("Opened in about:blank mode. Some game hosts may block embedding; use Launch to open directly in proxy.")


def on_copy_url(_event):
    if not last_generated_url:
        set_result("Generate a URL first to copy it.")
        return

    if navigator.clipboard and navigator.clipboard.writeText:
        promise = navigator.clipboard.writeText(last_generated_url)
        promise.then(lambda *_: set_result("Proxy URL copied to clipboard.")).catch(lambda *_: set_result(f"Copy failed. Manual URL: {last_generated_url}"))
    else:
        set_result(f"Copy failed. Manual URL: {last_generated_url}")


def on_toggle_cloak(_event):
    global cloaked
    cloaked = not cloaked
    if cloaked:
        document.title = "Google"
        cloak_toggle.textContent = "Tab Cloak: On"
        cloak_toggle.setAttribute("aria-pressed", "true")
        set_result("Tab cloak enabled.")
    else:
        document.title = "Interstellar Proxy UI"
        cloak_toggle.textContent = "Tab Cloak: Off"
        cloak_toggle.setAttribute("aria-pressed", "false")
        set_result("Tab cloak disabled.")


def on_quick_link(_event):
    target = _event.currentTarget
    address_input.value = target.dataset.target or ""
    address_input.focus()
    set_result(f"Selected quick link: {address_input.value}")


def on_games_search(_event):
    filter_games(games_search.value)


def on_load_more(_event):
    global visible_games
    visible_games += PAGE_SIZE
    render_games()


def on_games_click(event):
    global last_generated_url
    target = event.target

    if not getattr(target, "dataset", None):
        return

    game_url = target.dataset.gameUrl
    if not game_url:
        return

    address_input.value = game_url
    last_generated_url = to_proxy_url(game_url)
    set_result(f"Game selected. Click Launch to open: {last_generated_url}")


submit_proxy = create_proxy(on_submit)
open_blank_proxy = create_proxy(on_open_blank)
copy_url_proxy = create_proxy(on_copy_url)
cloak_proxy = create_proxy(on_toggle_cloak)
search_proxy = create_proxy(on_games_search)
load_more_proxy = create_proxy(on_load_more)
games_click_proxy = create_proxy(on_games_click)
resize_proxy = create_proxy(lambda event: (fit_canvas(), seed_stars()))
animate_stars_proxy = create_proxy(animate_stars)

form.addEventListener("submit", submit_proxy)
open_blank_button.addEventListener("click", open_blank_proxy)
copy_url_button.addEventListener("click", copy_url_proxy)
cloak_toggle.addEventListener("click", cloak_proxy)

for button in document.querySelectorAll(".link-pill"):
    button.addEventListener("click", create_proxy(on_quick_link))

games_search.addEventListener("input", search_proxy)
load_more_games_button.addEventListener("click", load_more_proxy)
games_grid.addEventListener("click", games_click_proxy)
window.addEventListener("resize", resize_proxy)

all_games = create_games_library()
filtered_games = list(all_games)
render_games()

fit_canvas()
seed_stars()
animate_stars()
