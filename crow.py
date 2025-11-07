import asyncio
import aiohttp
import time
import string
import itertools
import random

CONCURRENCY = 1500
TIMEOUT = 10

G, W, F, E, C = '\033[2;36m', '\033[1;37m', '\033[2;32m', '\033[1;31m', '\033[1;90m'

print(f'''
{C}
                               ...
                            ,d888a
                           d88888888a
                         a8888888888888a
                        d88888"8888888888b
                       d88888" 888888888888b
                      d888888"  "888888888888b
                     d8888888b"   "88888888888B
                    d888888888ba.   "8888888888B
                   d8888888888888ba.  "888888888b
                  d88888888888888888b.  "88888888D
                 d88888888888888888888a  "88888888
                 8888888888888888888888A  "8888888
                 88888888888888"88888888  "8888888
                 88888888888888"888888888b "888888
                 88888888888888"88888888888 "88888
                 "888888888888I"88888888888P "888"
                  "8888888888I"88888888888P  "8"
                    "8888888I"8888888888"
                       """"" "888888"
                             """""
{E}-----------------------------------------------
{W}   Tool      : {F}Crow {W}v2.0 (Accurate)
{W}   Credit    : {F}Reinhart
{W}   Portfolio : {F}www.reinhart.pages.dev
{W}   Telegram  : {F}@kiri0507
{E}-----------------------------------------------
''')

async def notify(s, user, stats, token, chat_id):
    stats['hits'] += 1
    with open('hits.txt', 'a') as f: f.write(f"{user}\n")
    url = f'https://api.telegram.org/bot{token}/sendMessage'
    payload = {'chat_id': chat_id, 'text': f"⚫ GITHUB HIT : @{user}"}
    try: await s.post(url, json=payload, timeout=TIMEOUT)
    except Exception: pass

async def check(s, user, proxy, stats, token, chat_id):
    url = f"https://github.com/{user}"
    try:
        async with s.head(url, proxy=proxy, timeout=TIMEOUT, allow_redirects=False) as resp:
            if resp.status == 404: await notify(s, user, stats, token, chat_id)
    except Exception: pass
    finally: stats['checked'] += 1

async def reporter(start_time, stats, total):
    while stats['checked'] < total:
        elapsed = time.monotonic() - start_time
        rate = stats['checked'] / elapsed if elapsed > 0 else 0
        hits, checked = stats['hits'], stats['checked']
        progress = (checked / total) * 100
        print(f"{W}Hits: {F}{hits}{W} | Checked: {G}{checked}/{total}{W} ({progress:.1f}%) | Speed: {F}{rate:.0f}/s{W}", end='\r')
        await asyncio.sleep(0.1)

async def run():
    token = input(f'{W}ENTER YOUR BOT TOKEN > {F}')
    chat_id = input(f'{W}ENTER YOUR CHAT ID > {F}')
    use_proxies = input(f'{W}USE PROXIES? (y/n) > {F}').lower() == 'y'
    print(f'{E}-----------------------------------------------{W}')

    proxies = []
    if use_proxies:
        try:
            with open('proxies.txt', 'r') as f:
                proxies = [f'http://{line.strip()}' for line in f if line.strip()]
            if not proxies: raise FileNotFoundError
            print(f"{W}Loaded {G}{len(proxies)}{W} proxies.")
        except FileNotFoundError:
            print(f"{E}'proxies.txt' is missing or empty. Running without proxies.")
            use_proxies = False

    charset = string.ascii_lowercase + string.digits
    usernames = [''.join(p) for p in itertools.product(charset, repeat=2)]
    usernames += [''.join(p) for p in itertools.product(charset, repeat=3)]
    
    total = len(usernames)
    stats = {'checked': 0, 'hits': 0}
    start_time = time.monotonic()

    print(f"{W}Generated {G}{total}{W} usernames. The hunt begins...")

    async with aiohttp.ClientSession(connector=aiohttp.TCPConnector(ssl=False)) as s:
        sem = asyncio.Semaphore(CONCURRENCY)
        async def task_wrapper(user):
            proxy = random.choice(proxies) if use_proxies else None
            async with sem: await check(s, user, proxy, stats, token, chat_id)

        reporter_task = asyncio.create_task(reporter(start_time, stats, total))
        await asyncio.gather(*(task_wrapper(user) for user in usernames))
        reporter_task.cancel()

    end_time = time.monotonic()
    elapsed = end_time - start_time
    rate = total / elapsed if elapsed > 0 else 0

    print(f"\n{E}-----------------------------------------------{W}")
    print(f"Hunt finished in {G}{elapsed:.2f}s{W}.")
    print(f"Total: {G}{total}{W} | Hits: {F}{stats['hits']}{W} | Avg Speed: {F}{rate:.0f}/s")
    print(f"Available usernames saved to {G}hits.txt{W}.")
    print(f"{E}-----------------------------------------------{W}")

if __name__ == "__main__":
    try: asyncio.run(run())
    except KeyboardInterrupt: print(f"\n{E}Aborted.{W}")
