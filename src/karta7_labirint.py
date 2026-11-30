"""7-karta. Labirint agenti: BFS va Q-learning. ishlat() -> yo'l [(qator, ustun), ...]

S - start, M - maqsad, # - devor, . - bo'sh katak.
"""
import random
from collections import deque

from .common import DATA, Natija

HARAKAT = [(-1, 0), (1, 0), (0, -1), (0, 1)]
MAX_QADAM = 200


def oqi():
    g = (DATA / "labirint.txt").read_text(encoding="utf-8").split()
    start = goal = None
    for r, q in enumerate(g):
        for c, b in enumerate(q):
            if b == "S":
                start = (r, c)
            elif b == "M":
                goal = (r, c)
    return g, start, goal


def bush(g, r, c):
    return 0 <= r < len(g) and 0 <= c < len(g[0]) and g[r][c] != "#"


def bfs(g, start, goal):
    """Kenglik bo'yicha qidiruv: eng qisqa yo'l (yo'q bo'lsa None)."""
    navbat, ota = deque([start]), {start: None}
    while navbat:
        h = navbat.popleft()
        if h == goal:
            yol = []
            while h is not None:
                yol.append(h)
                h = ota[h]
            return yol[::-1]
        for dr, dc in HARAKAT:
            y = (h[0] + dr, h[1] + dc)
            if bush(g, *y) and y not in ota:
                ota[y] = h
                navbat.append(y)
    return None


def qadam(g, h, a):
    """(yangi holat, mukofot, tugadimi)"""
    r, c = h[0] + HARAKAT[a][0], h[1] + HARAKAT[a][1]
    if not bush(g, r, c):
        return h, -5, False
    if g[r][c] == "M":
        return (r, c), 100, True
    return (r, c), -1, False


def q_oqit(g, start, goal, epizod=500, alfa=0.5, gamma=0.95, eps=0.1, seed=42):
    """Q-learning. Agent har epizodni FAQAT startdan boshlaydi, shuning uchun
    boshqa kataklarni kam ko'radi - bu 6-qadamdagi xatolarning manbai."""
    rnd = random.Random(seed)
    Q = {(r, c): [0.0] * 4 for r in range(len(g)) for c in range(len(g[0])) if g[r][c] != "#"}
    for _ in range(epizod):
        h = start
        for _ in range(MAX_QADAM):
            a = rnd.randrange(4) if rnd.random() < eps else max(range(4), key=lambda i: Q[h][i])
            y, mukofot, tugadi = qadam(g, h, a)
            Q[h][a] += alfa * (mukofot + gamma * (0.0 if tugadi else max(Q[y])) - Q[h][a])
            h = y
            if tugadi:
                break
    return Q


def agent_yoli(g, Q, start, goal):
    """O'rganilgan siyosat bo'yicha yurish; aylanib qolsa None."""
    h, yol, korilgan = start, [start], {start}
    while h != goal:
        a = max(range(4), key=lambda i: Q[h][i])
        y, _, _ = qadam(g, h, a)
        if y in korilgan:
            return None
        korilgan.add(y)
        yol.append(y)
        h = y
    return yol


def yarat() -> Natija:
    g, start, goal = oqi()
    bfs_qadam = len(bfs(g, start, goal)) - 1
    Q = q_oqit(g, start, goal)
    yol = agent_yoli(g, Q, start, goal)
    metrika = float((len(yol) - 1) - bfs_qadam) if yol else float(MAX_QADAM)

    def ishlat():
        return agent_yoli(g, Q, start, goal) or [start]

    xatolar = []
    for r in range(len(g)):
        for c in range(len(g[0])):
            if g[r][c] in "#M":
                continue
            if bfs(g, (r, c), goal) is None:
                xatolar.append({"boshlangich_katak": (r, c), "sabab": "maqsadga yo'l umuman yo'q"})
            elif agent_yoli(g, Q, (r, c), goal) is None:
                xatolar.append({"boshlangich_katak": (r, c),
                                "sabab": "yo'l bor, lekin agent aylanib qoldi (bu katakni o'qitishda kam ko'rgan)"})
    return Natija(7, "Labirint agenti", "BFS + Q-learning", metrika,
                  "agent qadamlari soni - BFS qadamlari soni (0 - eng yaxshi)", ishlat, xatolar, "ishlat()")
