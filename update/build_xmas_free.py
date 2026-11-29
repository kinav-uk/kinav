"""Free Christmas printables that people search for, each a taster of a £1.99 Kinav pack: one large-print word search
(with answers), 2 large-print bingo cards with calling words, a Christmas dinner cooking timetable and a Christmas
card list. Print from the page; nothing is saved or sent. build_guides adds the shop card for each (CROSS_SELL).
"""
import random

import build_pages
from build_free import SHEET_CSS, sheet

WS = "/printables/large-print-christmas-word-search/"
BINGO = "/printables/large-print-christmas-bingo/"
DINNER = "/printables/christmas-dinner-cooking-timetable/"
CARDS = "/printables/christmas-card-list/"
COUNTDOWN = "/printables/christmas-countdown-for-carers/"
GRANDKIDS = "/printables/christmas-activities-with-grandparents/"
CAREHOMES = "/for-care-homes/"
QUIZ = "/printables/christmas-quiz-for-older-people/"
GIFTS = "/articles/christmas-gifts-for-elderly-parents/"
SCAMS = "/articles/christmas-scams-older-people/"
XMAS_CSS = ('<style>.xm{background:#fff;color:#18232e;border:3px solid #1e5b3f;border-radius:18px;padding:18px;max-width:760px}'
            '.xm h2{font-size:28px;margin:0 0 6px;color:#a3262a}.xm .note{font-size:12px;margin:10px 0 0}'
            '.shopnote{border:2px solid #e9c46a;background:#fdf6e3;border-radius:16px;padding:16px}'
            '@media print{@page{margin:10mm}.xm{border:0;padding:0;max-width:none}.xm h2{color:#000}}</style>')
SHOP_IMG = '<img src="/shop-img/%s.jpg" alt="" width="110" height="110" style="width:110px;height:110px;border-radius:12px;flex:none">'


def shop(k, head, line, links):
    """The 'want the full pack?' box, straight under the free printable."""
    if k not in links:
        return ""
    return ('<section class="shopnote noprint stack-sm"><h2>%s</h2>'
            '<a href="%s" rel="noopener" style="display:flex;gap:14px;align-items:center;text-decoration:none;color:inherit">%s'
            '<span>%s<br><b style="color:#a3262a">See the full pack in the Kinav shop on Etsy ›</b></span></a>'
            '<p class="small muted">An instant download to print at home. Everything on kinav.co.uk stays free.</p></section>' % (head, links[k], SHOP_IMG % k, line))


def grid(words, seed, n=10):
    """Words across and down only, never backwards, as in the paid pack."""
    rnd = random.Random(seed)
    for _ in range(2000):
        g = [[None] * n for _ in range(n)]; pos = {}; ok = True
        for wd in sorted(words, key=len, reverse=True):
            for _ in range(300):
                d = rnd.choice([(0, 1), (1, 0)])
                r = rnd.randrange(n - (len(wd) - 1) * d[0]); c = rnd.randrange(n - (len(wd) - 1) * d[1])
                cells = [(r + i * d[0], c + i * d[1]) for i in range(len(wd))]
                if all(g[a][b] in (None, ch) for (a, b), ch in zip(cells, wd)):
                    for (a, b), ch in zip(cells, wd):
                        g[a][b] = ch
                    pos[wd] = cells; break
            else:
                ok = False; break
        if ok:
            for a in range(n):
                for b in range(n):
                    g[a][b] = g[a][b] or rnd.choice("ABCDEFGHIKLMNOPRSTUWY")
            return g, {cell for cells in pos.values() for cell in cells}
    raise RuntimeError("couldn't place " + str(words))


def ws_page(updated, links):
    words = "WRAPPING RIBBON PAPER CARDS STAMPS TAGS LIST SHOPS BAGS POSTMAN".split()
    g, ans = grid(words, 1225)
    rows = "".join("<tr>%s</tr>" % "".join('<td%s>%s</td>' % (' class="a"' if (a, b) in ans else "", g[a][b]) for b in range(10)) for a in range(10))
    ticks = "".join("<li>%s</li>" % w.title() for w in sorted(words))
    body = [XMAS_CSS, '<style>.ws{border-collapse:collapse;margin:8px auto;width:100%;max-width:560px;table-layout:fixed}'
            '.ws td{text-align:center;font:700 clamp(20px,6vw,34px)/1 Arial,sans-serif;padding:0;height:clamp(32px,9vw,54px);border:1px solid #e6dccb}'
            '.ws.show td.a{background:#e9c46a}.wl{columns:2;font-size:20px;list-style:none;padding:0;margin:12px 0 0}.wl li:before{content:"\\2610  "}'
            '@media print{.ws td{font-size:30px;height:50px}.ws.show td.a{background:none}}</style>',
            '<div class="stack-sm noprint"><h1>Free large-print Christmas word search</h1>'
            '<p class="lede">A Christmas shopping word search in big, clear letters, for older relatives, family and care homes. '
            'Words go across and down only, never backwards, so they\'re easier to find.</p>'
            '<p><button class="btn" type="button" onclick="print()">Print the word search</button> '
            '<button class="btn btn-ghost" type="button" onclick="document.querySelector(\'.ws\').classList.toggle(\'show\')">Show or hide the answers</button></p></div>',
            '<div class="xm"><h2>Christmas shopping</h2><table class="ws" aria-label="Word search grid">%s</table>'
            '<p style="font-weight:700;margin:12px 0 0">Find these 10 words</p><ul class="wl">%s</ul>'
            '<p class="note">Large-print Christmas word search · Free from kinav.co.uk</p></div>' % (rows, ticks),
            shop("christmas-word-search", "Want 12 more?", "<b>Large-print Christmas word searches</b><br>12 puzzles: Christmas dinner, the Nativity, "
                 "Santa's reindeer, pantomime, Boxing Day and more, with the answers at the back.", links),
            '<section class="panel noprint"><h2>Tips</h2><ul><li>Print one for each person, or do it together on a big screen.</li>'
            '<li>Use a highlighter instead of a pen, if that\'s easier to hold.</li><li>Talk about the words as you find them: who did the Christmas shopping when they were young?</li></ul>'
            '<p>More free ideas: <a href="/activities/christmas/">24 free Christmas activities</a> and <a href="%s">free large-print Christmas bingo</a>.</p></section>' % BINGO]
    return WS, build_pages.page(WS, "Free large-print Christmas word search for seniors: printable, with answers | Kinav",
                                "A free large-print Christmas word search to print, for older people, family and care homes. Big letters, across and down only, with the answers.",
                                "\n".join(body), updated, kind="guide")


BINGO_WORDS = ["Robin", "Holly", "Cracker", "Stocking", "Snowman", "Pudding", "Star", "Bell", "Candle", "Reindeer", "Mince pie", "Present",
               "Turkey", "Angel", "Sleigh", "Snowflake", "Tinsel", "Santa", "Carol", "Wreath", "Bauble", "Chimney", "Sprouts", "Elf"]


def bingo_page(updated, links):
    rnd = random.Random(2412)
    cards = [rnd.sample(BINGO_WORDS, 16) for _ in range(2)]
    def card(n, ws):
        return ('<div class="xm bc"><h2>Christmas bingo: card %d</h2><table class="bg">%s</table><p class="note">Large-print Christmas bingo · Free from kinav.co.uk</p></div>'
                % (n, "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % w for w in ws[r * 4:r * 4 + 4]) for r in range(4))))
    body = [XMAS_CSS, '<style>.bg{border-collapse:collapse;width:100%;table-layout:fixed}.bg td{border:2px solid #a3262a;text-align:center;'
            'font:700 clamp(12px,3.5vw,26px)/1.15 Arial,sans-serif;height:clamp(64px,17vw,110px);padding:3px;background:#fbf5ec;overflow-wrap:anywhere}'
            '.bc{margin:14px 0}.calls{columns:3;font-size:19px;list-style:none;padding:0}@media(max-width:560px){.calls{columns:2}}@media print{.bc{break-after:page}.bg td{height:150px;font-size:30px}}</style>',
            '<div class="stack-sm noprint"><h1>Free large-print Christmas bingo for seniors</h1>'
            '<p class="lede">Two Christmas word bingo cards in big, clear letters, plus the calling words. For older relatives, family gatherings and care homes.</p>'
            '<p><button class="btn" type="button" onclick="print()">Print the cards</button></p></div>',
            card(1, cards[0]), card(2, cards[1]),
            '<div class="xm"><h2>Calling words</h2><p>Print this page, cut the words out and pull them from a bowl. Cross off the words as they\'re called: '
            'first to get a line wins, then play on for a full house.</p><ul class="calls">%s</ul></div>' % "".join("<li>%s</li>" % w for w in BINGO_WORDS),
            shop("christmas-bingo", "Playing with more people?", "<b>Large-print Christmas bingo</b><br>20 different cards, calling cards to cut out "
                 "and a caller's checklist, for up to 20 players.", links),
            '<section class="panel noprint"><h2>Tips</h2><ul><li>Play for chocolate coins or small wrapped prizes.</li>'
            '<li>Pair up anyone who finds it hard to see or hold a pen: one calls, one crosses off.</li><li>Say a word about each one as it\'s called: "Who had a real tree?"</li></ul>'
            '<p>More free ideas: <a href="/activities/christmas/">24 free Christmas activities</a> and a <a href="%s">free large-print Christmas word search</a>.</p></section>' % WS]
    return BINGO, build_pages.page(BINGO, "Free large-print Christmas bingo for seniors: printable cards | Kinav",
                                   "Free large-print Christmas bingo cards to print, with calling words. For older people, family Christmas and care homes.",
                                   "\n".join(body), updated, kind="guide")


def dinner_page(updated, links):
    times = ["Night before", "Morning", "", "", "2 hours to go", "", "1 hour to go", "", "30 minutes to go", "Dinner time", "Afternoon"]
    rows = [t or "Row %d" % i for i, t in enumerate(times, 1)]
    html = sheet("Christmas Day cooking timetable", ["Time", "Job", "Who"], rows, "Write each job against its time, working back from dinner")
    for i, t in enumerate(times, 1):
        if not t:
            html = html.replace('<td class="l">Row %d</td>' % i, '<td><input aria-label="Time"></td>')
    body = ['<style>.sh th:nth-child(2){width:46%}</style>']
    return DINNER, build_pages.page(DINNER, "Free Christmas dinner cooking timetable: printable planner | Kinav",
                                    "A free Christmas Day cooking timetable to print or fill in: work back from dinner time, so everything is ready together. With tips for hosting older relatives.",
                                    "\n".join(body + _free(html, "Free Christmas dinner cooking timetable",
                                              "Work back from the time you want to eat, so the turkey, potatoes and veg are ready together. Print it, or type into it here and then print.",
                                              ["Write dinner time first, then work back: when the turkey goes in, when it comes out to rest, when the potatoes go in.",
                                               "Give jobs away: someone on drinks, someone on the table, someone keeping an older guest company.",
                                               "Ask older guests what helps: a chair with arms, softer food, a quiet corner after dinner."],
                                              shop("christmas-dinner-planner", "Planning the whole day?", "<b>Christmas dinner planner</b><br>Who's coming and what they need, "
                                                   "the menu, shopping list, cooking timetable, seating plan and a Christmas week countdown.", links))),
                                    updated, kind="guide")


def cards_page(updated, links):
    html = sheet("Christmas card list", ["Name", "Address", "Sent", "Got one"], ["Row %d" % i for i in range(1, 15)], "Keep it for next year", label_first=False)
    html = html.replace("<th>Name</th>", '<th style="width:28%">Name</th>').replace("<th>Address</th>", '<th style="width:44%">Address</th>')
    return CARDS, build_pages.page(CARDS, "Free Christmas card list printable: track cards sent and received | Kinav",
                                   "A free Christmas card list to print or fill in: names, addresses, sent and received. Keep it for next year.",
                                   "\n".join(_free(html, "Free Christmas card list",
                                                   "Who you've sent cards to, and who sent one back. Print it, or type into it here and then print.",
                                                   ["Start from last year's cards, if you kept them.", "Write cards together with an older relative: they say it, you write it.",
                                                    "Keep the list in the Christmas decorations box for next year."],
                                                   shop("christmas-card-list-tags", "Gift tags too?", "<b>Christmas card list and gift tags</b><br>A fillable card list, "
                                                        "plus 16 large-print gift tags with a big To and From.", links))),
                                   updated, kind="guide")


# Christmas countdown for carers: (when, [(job, [(link label, Etsy pack key or free page path)])]). Packs link to Etsy, paths to free pages.
WEEKS = [
 ("Late November", [("Agree who's with Mum or Dad on each day over Christmas, and who's hosting.", [("Free family handover sheet", "/printables/family-care-handover-sheet/")]),
                    ("Write the gift list and a budget.", [("Christmas gift planner", "christmas-gift-planner")]),
                    ("Start the Christmas card list.", [("Free card list", CARDS), ("Card list and gift tags", "christmas-card-list-tags")]),
                    ("Check when pensions and benefits are paid over Christmas: they're often paid early.", [])]),
 ("1 to 7 December", [("Order repeat prescriptions early, and check the pharmacy's holiday opening hours.", []),
                      ("Ask the care agency or care home about visits and plans over Christmas.", []),
                      ("Plan Christmas dinner: who's coming and what each guest needs.", [("Christmas dinner planner", "christmas-dinner-planner")]),
                      ("Book any travel or taxis for older relatives.", [])]),
 ("8 to 14 December", [("Write and post the cards.", [("Card list and gift tags", "christmas-card-list-tags")]),
                       ("Buy and wrap the presents, with gift tags everyone can read.", [("Large-print gift tags", "christmas-card-list-tags")]),
                       ("Choose games for Christmas Day that everyone can join.", [("Retro Christmas games", "retro-christmas-games"), ("Christmas bingo", "christmas-bingo"), ("Free bingo cards", BINGO)]),
                       ("Visiting a care home? Take something to talk about.", [("Let's Talk Christmas cards", "christmas-cards")])]),
 ("15 to 21 December", [("Book a food delivery slot, or plan the big shop.", []),
                        ("Write the Christmas Day cooking timetable.", [("Free cooking timetable", DINNER)]),
                        ("Put an emergency information sheet on the fridge.", [("Free emergency sheet", "/printables/emergency-information-sheet/")]),
                        ("Check the heating works, and the numbers to call in a power cut.", [("Free phone numbers list", "/printables/important-phone-numbers-list/")])]),
 ("Christmas week", [("Collect the prescriptions.", []),
                     ("Set up a quiet room and a comfortable chair for older guests.", []),
                     ("Print the puzzles and games: no postage needed.", [("Christmas word searches", "christmas-word-search"), ("Free word search", WS)]),
                     ("Make a plan for who drives older relatives home.", [])]),
 ("Christmas Day", [("Keep to usual mealtimes and rest times where you can.", []),
                    ("Play a game everyone can join, from Grandma to the grandchildren.", [("Christmas bingo", "christmas-bingo"), ("Retro Christmas games", "retro-christmas-games")]),
                    ("Take a few minutes for yourself.", [])]),
 ("After Christmas", [("Note what worked, and what to change next year.", []),
                      ("Put a big, clear calendar up for the new year.", [("2027 large-print calendar", "calendar-2027"), ("Free 2027 calendar", "/printables/large-print-calendar-2027/")]),
                      ("Feeling worn out? Ask the council for a free carer's assessment.", [("Free letter to ask", "/letters/carers-assessment-request-letter/")])]),
]


def countdown_page(updated, links):
    def link(label, k):
        if k.startswith("/"):
            return '<a href="%s">%s</a>' % (k, label)
        return '<a href="%s" rel="noopener">%s <span class="muted">(Kinav shop on Etsy)</span></a>' % (links[k], label) if k in links else ""
    weeks = ""
    for when, jobs in WEEKS:
        items = "".join('<li><label><input type="checkbox"> %s</label>%s</li>' % (
            job, ('<span class="cdl noprint">Helps: %s</span>' % " · ".join(x for x in (link(l, k) for l, k in ls) if x)) if ls else "") for job, ls in jobs)
        weeks += '<div class="cdw"><h2>%s</h2><ul>%s</ul></div>' % (when, items)
    body = [XMAS_CSS, '<style>.cdw h2{font-size:22px;margin:14px 0 6px;color:#1e5b3f}.cdw ul{list-style:none;padding:0;margin:0}'
            '.cdw li{padding:8px 0;border-bottom:1px solid #e6e1d6;font-size:18px}.cdw input{width:22px;height:22px;vertical-align:-4px;margin-right:6px}'
            '.cdl{display:block;font-size:14px;margin:4px 0 0 34px}@media print{.cdw li{font-size:14px;padding:4px 0}.cdw h2{font-size:16px;color:#000}}</style>',
            '<div class="stack-sm noprint"><h1>Christmas countdown for carers: a free to-do list</h1>'
            '<p class="lede">Caring for an older parent and getting ready for Christmas? Here\'s what to do and when, week by week, so nothing gets missed. '
            'Tick things off here, or print it. Nothing you tick is saved or sent anywhere.</p>'
            '<p><button class="btn" type="button" onclick="print()">Print the list</button></p></div>',
            '<div class="xm">%s<p class="note">Christmas countdown for carers · Free from kinav.co.uk</p></div>' % weeks,
            shop("christmas-bundle", "Want it all in one go?", "<b>The Kinav Christmas bundle</b><br>Christmas games, a gift planner and conversation cards "
                 "for older relatives, in one instant download.", links),
            '<section class="panel noprint"><h2>More free Christmas help</h2><ul><li><a href="/articles/christmas-signs-parent-needs-help/">Visiting at Christmas: signs a parent may need more help</a></li>'
            '<li><a href="/articles/christmas-when-a-parent-has-dementia/">Christmas when a parent has dementia</a></li>'
            '<li><a href="/activities/christmas/">24 free Christmas activities</a></li></ul></section>']
    return COUNTDOWN, build_pages.page(COUNTDOWN, "Christmas countdown checklist for carers: free printable to-do list | Kinav",
                                       "A free week-by-week Christmas to-do list for families caring for an older parent: prescriptions, visits, presents, dinner and games. Tick it off or print it.",
                                       "\n".join(body), updated, kind="guide")


GK_IDEAS = [("Ask Grandma", "Take turns asking questions about Christmas long ago. Print the free cards below."),
            ("Then or now?", "Name something Christmassy: black and white telly, video calls, crackers. Was it then, now, or both?"),
            ("Teach me, I'll teach you", "Grandad teaches a card game like Snap, and the grandchild teaches him a selfie or an emoji."),
            ("Bake together", "Chocolate cornflake nests need no oven: grandparents stir, children spoon and decorate."),
            ("A paper chain of love", "On each strip, write something you love about each other, then loop them together for the tree."),
            ("A memory jar", "Write a Christmas memory on a slip of paper each visit, and read them all out next year."),
            ("Picture bingo", "Pictures and big words, so non-readers and anyone with poor eyesight can join in."),
            ("Say it, draw it", "One describes a Christmas thing without saying it, the other draws it."),
            ("Carols and old songs", "Ask which carol they sang at school, and sing it together. Music often brings back the best stories."),
            ("Make a keepsake", "A photo, a handprint each and \"Our Christmas\" written underneath. Keep it with the decorations.")]
GK_CARDS = ["What was Christmas like when you were my age?", "What was the best present you ever got?", "What did you find in your stocking?",
            "What games did you play at Christmas?", "Did it snow when you were little?", "What Christmas tradition should we keep?"]


def grandkids_page(updated, links):
    ideas = "".join("<li><b>%s</b> %s</li>" % (h if h.endswith("?") else h + ".", t) for h, t in GK_IDEAS)
    cards = "".join('<div class="gkc">%s</div>' % q for q in GK_CARDS)
    body = [XMAS_CSS, '<style>.gkg{display:grid;grid-template-columns:repeat(2,1fr);gap:0;margin-top:8px}'
            '.gkc{border:2px dashed #b9b2a3;border-top:8px solid #a3262a;min-height:120px;display:flex;align-items:center;justify-content:center;'
            'text-align:center;font-weight:700;font-size:clamp(17px,4.4vw,24px);padding:14px;line-height:1.25}'
            '.gkc:nth-child(4n+2),.gkc:nth-child(4n+3){border-top-color:#1e5b3f}@media print{.gkc{min-height:200px;font-size:24px}}</style>',
            '<div class="stack-sm noprint"><h1>10 things to do with Grandma and Grandad at Christmas</h1>'
            '<p class="lede">Visiting grandparents over Christmas? Here are 10 easy activities for grandchildren and grandparents to do together, for ages 6 to 96. '
            'Plus 6 free \"Ask Grandma\" question cards to print.</p></div>',
            '<section class="panel noprint"><h2>10 ideas</h2><ol>%s</ol></section>' % ideas,
            '<div class="stack-sm noprint"><h2>Free \"Ask Grandma\" cards</h2><p>Print, cut out and put them in a bowl. Take turns to pick one.</p>'
            '<p><button class="btn" type="button" onclick="print()">Print the cards</button></p></div>',
            '<div class="xm"><h2>Ask Grandma, ask Grandad</h2><div class="gkg">%s</div><p class="note">Free from kinav.co.uk</p></div>' % cards,
            shop("grandkids-christmas", "Want the whole pack?", "<b>Grandma, Grandad and Me</b><br>22 large-print pages: 24 question cards, interview pages, "
                 "then or now, picture bingo, say it draw it, a no-bake recipe and a Christmas keepsake page.", links),
            '<section class="panel noprint"><h2>If Grandma or Grandad has memory problems</h2><ul>'
            '<li>Follow their lead: if a question doesn\'t spark anything, move on. There are no wrong answers.</li>'
            '<li>Pictures, music and making things together often work better than questions.</li>'
            '<li>Keep it short, and stop while it\'s still fun.</li>'
            '<li>Explain gently to children beforehand that Grandma might repeat things or forget names.</li></ul>'
            '<p>More: <a href="/articles/christmas-when-a-parent-has-dementia/">Christmas when a parent has dementia</a> · '
            '<a href="/printables/large-print-christmas-bingo/">free large-print Christmas bingo</a> · <a href="/activities/christmas/">24 free Christmas activities</a></p></section>']
    return GRANDKIDS, build_pages.page(GRANDKIDS, "10 Christmas activities for grandchildren and grandparents, with free printable cards | Kinav",
                                       "Easy Christmas activities for grandchildren and grandparents to do together, ages 6 to 96, with free \"Ask Grandma\" question cards to print.",
                                       "\n".join(body), updated, kind="guide")


CH_FREE = [("/activities/christmas/", "24 free Christmas activities", "one for every day of December"),
           ("/activities/", "Activity ideas for every month", "with dates to plan around in 2027"),
           (BINGO, "Large-print Christmas bingo", "2 free cards and the calling words"),
           (WS, "Large-print Christmas word search", "words across and down only, with answers"),
           ("/printables/reminiscence-questions/", "Reminiscence questions", "to start a conversation"),
           ("/printables/large-print-calendar-2027/", "Large-print 2027 calendar", "for a resident's room"),
           ("/printables/what-to-talk-about-in-a-care-home-visit/", "What to talk about on a visit", "to share with families")]
# (product key, name, one line)
CH_PACKS = [("christmas-activity-programme", "24 Days of December", "A ready-to-run Christmas activity for every day of Advent."),
            ("retro-christmas-games-care-home", "Retro Christmas games for care homes", "1950s to 1980s Christmas quiz, bingo and charades, in large print."),
            ("christmas-cards-care-home", "Care home Christmas activity pack", "Christmas conversation cards, a quiz and a word search."),
            ("christmas-bingo", "Large-print Christmas bingo", "20 bingo cards with big, clear words, and the calling words."),
            ("reminiscence-cards", "Let's Talk reminiscence cards", "128 conversation cards, with blank ones to write your own."),
            ("calendar-2027", "2027 large-print calendar", "Big, clear dates with UK bank holidays.")]


def carehomes_page(updated, links):
    free = "".join('<li><a href="%s">%s</a>: %s</li>' % (u, t, d) for u, t, d in CH_FREE)
    packs = "".join('<a class="chp" href="%s" rel="noopener">%s<span><b>%s</b><br>%s</span></a>' % (links[k], SHOP_IMG % k, n, d)
                    for k, n, d in CH_PACKS if k in links)
    body = [XMAS_CSS, '<style>.chg{display:grid;gap:12px}.chp{display:flex;gap:14px;align-items:center;text-decoration:none;color:inherit;'
            'background:#fff;border:2px solid #e6e1d6;border-radius:16px;padding:12px}.chp:hover{border-color:#e9c46a}</style>',
            '<div class="stack-sm"><h1>Kinav for care homes</h1>'
            '<p class="lede">Free, large-print activities and printables for activity coordinators in care homes and day centres. '
            'Easy to run, easy to read, and made in the UK.</p></div>',
            '<section class="panel"><h2>Free to print</h2><ul>%s</ul></section>' % free,
            '<section class="shopnote stack-sm"><h2>Care home packs in the Kinav shop on Etsy</h2>'
            '<p>Ready-made packs to print. Instant download, no postage.</p><div class="chg">%s</div>'
            '<p class="small muted">Everything on kinav.co.uk stays free.</p></section>' % packs,
            '<section class="panel"><h2>Tips for running an activity</h2><ul>'
            '<li>Print in large type on plain paper, and keep each sheet to a few big items.</li>'
            '<li>Let everyone join in their own way: watching and listening counts.</li>'
            '<li>Music, photos and objects to hold often start the best conversations.</li>'
            '<li>Keep it short, and stop while it\'s still fun.</li></ul></section>']
    return CAREHOMES, build_pages.page(CAREHOMES, "Kinav for care homes: free large-print activities and printables for activity coordinators | Kinav",
                                       "Free large-print activities and printables for care homes and day centres: Christmas activities, bingo, word search, reminiscence questions and monthly ideas.",
                                       "\n".join(body), updated, kind="guide")


# Free Christmas quiz (added 26 Nov 2026): well-known answers only, two choices each so everyone can have a go.
QUIZ_QS = [("Which bird is the traditional centrepiece of a British Christmas dinner?", "Turkey", "Duck"),
           ("What was hidden in the Christmas pudding for luck?", "A silver sixpence", "A button"),
           ("In which year was the Queen's Christmas message first shown on television?", "1957", "1967"),
           ("Who sang White Christmas?", "Bing Crosby", "Frank Sinatra"),
           ("Which band had a Christmas hit with Merry Xmas Everybody in 1973?", "Slade", "Wizzard"),
           ("Which group sang I Wish It Could Be Christmas Everyday?", "Wizzard", "Mud"),
           ("Which double act's Christmas shows were a must-watch in the 1970s?", "Morecambe and Wise", "Cannon and Ball"),
           ("In which film does a boy fly through the night sky with a snowman?", "The Snowman", "Frosty"),
           ("What was Band Aid's 1984 Christmas single called?", "Do They Know It's Christmas?", "Last Christmas"),
           ("Who had the Christmas number one with Mistletoe and Wine in 1988?", "Cliff Richard", "Shakin' Stevens"),
           ("Which Pogues song with Kirsty MacColl came out in 1987?", "Fairytale of New York", "Stop the Cavalry"),
           ("Who made Christmas trees popular in Victorian Britain?", "Prince Albert", "Charles Dickens"),
           ("Which Charles Dickens story features Ebenezer Scrooge?", "A Christmas Carol", "Great Expectations"),
           ("What did mince pies once contain that they usually don't today?", "Meat", "Cheese"),
           ("Which reindeer has a very shiny red nose?", "Rudolph", "Dasher"),
           ("What do you call the day after Christmas Day?", "Boxing Day", "Twelfth Night"),
           ("What goes bang when two people pull it at the dinner table?", "A Christmas cracker", "A party popper"),
           ("Which magazine's Christmas double issue did families circle the TV programmes in?", "Radio Times", "The Beano"),
           ("What did children traditionally leave out for Father Christmas?", "A mince pie and a glass of sherry", "A cheese sandwich"),
           ("What was tinsel first made from, hundreds of years ago?", "Real silver", "Paper")]


def quiz_page(updated, links):
    rnd = random.Random(2512)
    items = ""
    for i, (q, right, wrong) in enumerate(QUIZ_QS, 1):
        a, b = (right, wrong) if rnd.random() < 0.5 else (wrong, right)
        items += '<li><b>%s</b><br>A: %s &nbsp; or &nbsp; B: %s</li>' % (q, a, b)
    answers = " · ".join("%d %s" % (i, r) for i, (q, r, w) in enumerate(QUIZ_QS, 1))
    body = [XMAS_CSS, '<style>.xm ol{font-size:20px;line-height:1.45;padding-left:28px}.xm li{margin:0 0 12px}.ans{font-size:14px;color:#5a6773;margin-top:14px}'
            '@media print{.xm ol{font-size:16px}.xm li{margin:0 0 6px}}</style>',
            '<div class="stack-sm noprint"><h1>Christmas quiz for older people: 20 questions with answers</h1>'
            '<p class="lede">A free large-print Christmas quiz for older relatives, care homes and family gatherings. Every question has two answers to choose from, '
            'so everyone can have a go. Print it, or read it out from your phone.</p>'
            '<p><button class="btn" type="button" onclick="print()">Print the quiz</button></p></div>',
            '<div class="xm"><h2>The Christmas memories quiz</h2><ol>%s</ol><p class="ans"><b>Answers:</b> %s</p><p class="note">Free from kinav.co.uk</p></div>' % (items, answers),
            shop("retro-christmas-games", "Want a quiz for every decade?", "<b>Retro Christmas Games</b><br>Christmas quizzes from the 1950s, 60s, 70s and 80s, "
                 "so everyone plays their own decade. With bingo, carols, charades and an easy mode.", links),
            shop("retro-christmas-games-care-home", "Running it in a care home?", "<b>Retro Christmas Games: care home edition</b><br>Four decades of quizzes, bingo and carols, "
                 "licensed for your home.", links),
            '<section class="panel noprint"><h2>Tips for a happy quiz</h2><ul>'
            '<li>Read each question twice, slowly, and give both answers.</li>'
            '<li>Play in teams, so nobody is put on the spot.</li>'
            '<li>Let the questions lead to stories: "Did you have a sixpence in your pudding?"</li>'
            '<li>Stop while it\'s still fun. Ten questions is plenty for some people.</li></ul>'
            '<p>More free ideas: <a href="/printables/large-print-christmas-bingo/">large-print Christmas bingo</a> · '
            '<a href="/printables/large-print-christmas-word-search/">Christmas word search</a> · <a href="/activities/christmas/">24 free Christmas activities</a></p></section>']
    return QUIZ, build_pages.page(QUIZ, "Christmas quiz for older people: 20 large-print questions with answers (free) | Kinav",
                                  "A free large-print Christmas quiz for older people, care homes and families: 20 nostalgic questions, each with two answers to choose from, and the answers.",
                                  "\n".join(body), updated, kind="guide")


# Christmas gift guide (added 26 Nov 2026): plain ideas, no affiliate links; Kinav printables shown where they fit.
GIFT_GROUPS = [("Time together", "Often the best present of all.", [
                   ("An afternoon of games", "A quiz from their own decade, bingo and carols, with the family round the table.", "retro-christmas-games"),
                   ("A trip out", "Afternoon tea, a garden centre, a pantomime or a favourite place from years ago. Make it a voucher with a date on it."),
                   ("A regular visit or call", "A handwritten promise for a call every Sunday or a monthly lunch can mean more than anything in a box.")]),
               ("Memories", "For the parent who says they don't need anything.", [
                   ("A memory conversation pack", "Picture and question cards that get the stories flowing over Christmas.", "christmas-cards"),
                   ("A photo book or framed photo", "Old family photos, labelled with names and years, so the stories aren't lost."),
                   ("A life story book", "A book of questions about their life, to fill in together over a few visits.")]),
               ("Easy everyday help", "Small things that make each day a little easier.", [
                   ("A large-print calendar", "Big, clear dates for appointments, visits and birthdays.", "calendar-2027"),
                   ("A big-button phone or a digital clock with the day", "Easier to use, and handy for keeping track of the days."),
                   ("A cosy throw and warm slippers", "Something soft and warm for winter evenings.")]),
               ("A card they'll keep", "Because the card often stays on the mantelpiece longest.", [
                   ("A vintage Christmas card", "A 1950s-style card with Christmas in the 1950s inside. Print it tonight, no postage.", "christmas-tree-card"),
                   ("Or the Christmas Express card", "A steam train card with Christmas through the decades inside.", "christmas-express-card")])]


def gifts_page(updated, links):
    body = [XMAS_CSS, '<style>.gg{display:grid;gap:12px}.gi{background:#fff;border:2px solid #e6e1d6;border-radius:16px;padding:14px}'
            '.gi h3{margin:0 0 4px;font-size:19px}.gi a.k{display:flex;gap:12px;align-items:center;text-decoration:none;color:inherit;margin-top:8px}'
            '.gi a.k img{width:80px;height:80px;border-radius:10px;flex:none}.gi a.k b{color:#a3262a}</style>',
            '<div class="stack-sm"><h1>Christmas gifts for elderly parents and grandparents (UK)</h1>'
            '<p class="lede">Stuck for a present for Mum, Dad, Nan or Grandad, especially one who "doesn\'t need anything"? '
            'Here are thoughtful gift ideas that bring people together, bring back memories and make everyday life a little easier.</p></div>']
    for title, sub, items in GIFT_GROUPS:
        cards = ""
        for it in items:
            name, line = it[0], it[1]
            k = it[2] if len(it) > 2 else None
            extra = ""
            if k and k in links:
                extra = ('<a class="k" href="%s" rel="noopener"><img src="/shop-img/%s.jpg" alt="" loading="lazy" width="80" height="80">'
                         '<span>From the Kinav shop on Etsy: an instant download to print at home.<br><b>See it on Etsy ›</b></span></a>' % (links[k], k))
            cards += '<div class="gi"><h3>%s</h3><p>%s</p>%s</div>' % (name, line, extra)
        body.append('<section class="stack-sm"><h2>%s</h2><p>%s</p><div class="gg">%s</div></section>' % (title, sub, cards))
    body.append('<section class="panel"><h2>Tips for choosing</h2><ul>'
                '<li>Think about what they enjoy now, not just what they used to do.</li>'
                '<li>For someone in a care home, ask the staff what\'s allowed and what space there is.</li>'
                '<li>Label photos and gifts clearly, with big writing.</li>'
                '<li>If they really don\'t want things, give your time: it\'s usually what they want most.</li></ul>'
                '<p>More free Christmas ideas: <a href="%s">a free Christmas quiz for older people</a> · '
                '<a href="/printables/christmas-activities-with-grandparents/">10 things to do with Grandma and Grandad</a> · '
                '<a href="/activities/christmas/">24 free Christmas activities</a> · <a href="/planners/">The Kinav Shop</a></p></section>' % QUIZ)
    return GIFTS, build_pages.page(GIFTS, "Christmas gifts for elderly parents and grandparents (UK): thoughtful ideas | Kinav",
                                   "Thoughtful Christmas gift ideas for elderly parents and grandparents in the UK, including those who don't need anything: time together, memories and everyday help.",
                                   "\n".join(body), updated, kind="guide")


# Shared in local Facebook groups with the scam alert reels (Dec 2026): what each scam looks like and what to do.
SCAM_LIST = [
    ("Fake Winter Fuel Payment texts", "A text saying they need to \"apply\" or \"confirm their details\" to get the Winter Fuel Payment, with a link.",
     "In England the Winter Fuel Payment is paid automatically. There's nothing to apply for, and the government won't text asking for bank details. Don't click. Forward the text to 7726."),
    ("\"We missed you\" delivery texts", "A text about a parcel that couldn't be delivered, asking for a small fee to redeliver it.",
     "Don't click the link. Check deliveries on the shop's or courier's own app or website. Forward the text to 7726, then delete it."),
    ("\"This is your bank\" calls", "A call saying their account is at risk and money must be moved to a \"safe account\", sometimes from someone claiming to be the police.",
     "Banks and the police never ask anyone to move money. Hang up, wait a minute, then call 159 from a different phone if possible. 159 connects to most UK banks."),
    ("Energy rebate texts and emails", "A message saying they're owed money off their energy bill and need to enter card details to get it.",
     "Energy companies take money off bills themselves. Don't click. If unsure, call the number on a real bill."),
    ("Doorstep cold callers", "Someone at the door saying the roof, gutters or drive needs urgent work before Christmas, for cash.",
     "They don't have to open the door. Genuine energy and water staff carry ID and can be checked by calling the company. Our free No Cold Callers sign helps."),
    ("Too-good-to-be-true deals", "Big discounts on social media, especially asking to pay by bank transfer.",
     "Pay by card, not bank transfer: card payments have more protection. If a deal looks too good to be true, it usually is."),
]


def scams_page(updated, links):
    cards = "".join('<section class="panel stack-sm"><h2>%d. %s</h2><p><b>What it looks like:</b> %s</p><p><b>What to do:</b> %s</p></section>'
                    % (n, build_pages.e(t), build_pages.e(a), build_pages.e(b)) for n, (t, a, b) in enumerate(SCAM_LIST, 1))
    body = ['<div class="stack-sm"><h1>Christmas scams to warn Mum and Dad about (UK)</h1>'
            '<p class="lede">Scammers are busiest in the run-up to Christmas, and older people are often targeted. '
            'Here are 6 common scams, what they look like and what to do. Share this page with your family.</p></div>',
            '<section class="panel stack-sm"><h2>3 numbers worth knowing</h2><ul>'
            '<li><b>7726</b>: forward scam texts here, free.</li>'
            '<li><b>159</b>: to call your bank safely if you think it\'s a scam.</li>'
            '<li><b>101</b>: to report a scam to the police. In an emergency, call 999.</li></ul></section>',
            cards,
            '<section class="panel stack-sm"><h2>If money has gone</h2><p>Call the bank on 159 straight away: the sooner they know, the more chance of getting it back. '
            'Then report it to the police on 101. Being scammed is never anyone\'s fault, and it happens to clever, careful people.</p></section>',
            '<section class="panel"><h2>Free printables that help</h2><div class="grid">'
            '<a href="/printables/no-cold-callers-door-sign/">Free No Cold Callers door sign</a>'
            '<a href="/printables/important-phone-numbers-list/">Free large-print phone numbers list</a></div></section>']
    return SCAMS, build_pages.page(SCAMS, "Christmas scams to warn elderly parents about (UK): 6 to know | Kinav",
                                   "6 common Christmas scams targeting older people in the UK, from fake Winter Fuel Payment texts to \"your bank\" calls, and what to do. Free to share.",
                                   "\n".join(body), updated, kind="guide")


def _free(html, h1, lede, tips, shopbox):
    return [SHEET_CSS, '<div class="stack-sm noprint"><h1>%s</h1><p class="lede">%s What you type stays on this page: it isn\'t saved or sent anywhere.</p>'
            '<p><button class="btn" type="button" onclick="print()">Print it</button></p></div>' % (h1, lede), html, shopbox,
            '<section class="panel noprint"><h2>Tips</h2><ul>%s</ul><p>More free ideas: <a href="/activities/christmas/">24 free Christmas activities</a>.</p></section>'
            % "".join("<li>%s</li>" % t for t in tips)]


def pages(updated):
    import build_guides as bg
    links = bg.LISTING_LINKS
    return [ws_page(updated, links), bingo_page(updated, links), dinner_page(updated, links), cards_page(updated, links), countdown_page(updated, links), grandkids_page(updated, links),
            carehomes_page(updated, links), quiz_page(updated, links), gifts_page(updated, links), scams_page(updated, links)]
