"""The words and layout of every page. Edit text here, then run build.py."""

from html import escape
from pathlib import Path

from PIL import Image

IMG = Path(__file__).parent / "assets" / "img"
SIZES = {f.stem: Image.open(f).size for f in IMG.glob("*.webp")}


def im(key, height):
    """A logo at a fixed height. width/height stop the page jumping while it loads."""
    w, h = SIZES[key]
    return f"""<img src="assets/img/{key}.webp" alt="{NM[key]}" width="{round(height * w / h)}" height="{height}" style="display: block; height: {height}px; width: auto">"""


L = "https://www.linkedin.com/in/rafinugraha"
NM = {
    "s16": "S16 Research Ventures logo",
    "andalin": "Andalin logo",
    "popbox": "PopBox logo",
    "sosro": "Sosro logo",
    "unilever": "Unilever logo",
    "giant": "Giant logo",
    "toastmasters": "Toastmasters International logo",
    "sejutacita": "SejutaCita logo",
    "aiesec": "AIESEC logo",
    "itdc": "Injourney Tourism Development Corporation (ITDC) logo",
}
PAGES = [
    ("home", "Home"),
    ("work", "My work"),
    ("help", "How I can help"),
    ("recommendations", "Recommendations"),
    ("trading", "Crypto trading"),
    ("about", "About"),
    ("contact", "Get in touch"),
]


def lg(k, h, t=""):
    return f'<span class="lg">{im(k,h)}{t}</span>'


S16T = '<span class="wide">S16 Research<br>Ventures</span>'


# ---------- home
def home():
    return f"""<main class="main hm">
<div style="display: flex; flex-direction: column; justify-content: center">
<p class="up" style="margin-bottom: 10px; font-size: 20px; font-weight: 700; color: #1b1a19">Hi, I’m Rafi.</p>
<h1 class="up d1" style="font-size: clamp(37px, 4.7cqi, 66px)">I take new ideas to launch and help them grow.</h1>
<p class="lead up d2" style="margin-top: 18px; max-width: 600px">I’m a strategic partner to founders and product teams. In about 8 years across strategy, product, operations and Web3, I have worked side by side with founders and company leaders, led 25 people and built a team from zero.</p>
<p class="lead up d2" style="margin-top: 12px; max-width: 600px">Today I trade and invest in crypto independently, and I’m looking for the next team to build with.</p>
<div class="up d3" style="display: flex; flex-wrap: wrap; gap: 12px; margin-top: 24px">
<a class="btn" href="work.html">See my work</a>
<a class="btn alt" href="contact.html">Get in touch</a>
</div>
<p style="margin-top: 16px; font-size: 15px">Based in Jakarta. Open to remote work and relocation.</p>
<div class="up d4" style="margin-top: 22px">
<p style="font-size: 15px; font-weight: 700">Where I’ve worked and led</p>
<div class="lgs">{im('andalin',25)}{im('s16',31)}{im('popbox',36)}{im('sejutacita',34)}{im('toastmasters',40)}{im('itdc',38)}{im('aiesec',19)}</div>
</div>
</div>
<div class="panel up d2" style="align-items: center; justify-content: center; gap: 56px">
<div>
<div class="snap">
<div aria-hidden="true" style="position: absolute; inset: 6% -9% -7% 9%; border-radius: 30px; background: #8f8b84; transform: rotate(5deg)"></div>
<img src="assets/img/portrait.webp" alt="Portrait of Rafi Nugraha" width="864" height="1080" fetchpriority="high" style="position: relative; display: block; width: 100%; height: auto; aspect-ratio: 5 / 6; object-fit: cover; object-position: 50% 18%; border-radius: 26px; border: 7px solid #ffffff; box-sizing: border-box; transform: rotate(-3deg)">
</div>
</div>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; width: 100%; padding: 18px 20px; box-sizing: border-box; background: #ffffff; border-radius: 18px">
<div><span class="num">8</span><span class="cap" style="color: #595753">years across four fields</span></div>
<div><span class="num">25</span><span class="cap" style="color: #595753">people led at Andalin</span></div>
<div><span class="num">50+</span><span class="cap" style="color: #595753">features launched</span></div>
</div>
</div>
</main>"""


# ---------- work
def work():
    big = lambda k, c, logo, a, b, t, d, i: f"""<a class="st {c} up d{i}" href="{k}.html">
<span class="top">{logo}<span class="tr">{f'<span class="num">{a}</span>' if b else a}{f'<span class="cap">{b}</span>' if b else ''}</span></span>
<h2>{t}</h2>
<p>{d}</p>
<span class="go">Read the story</span>
</a>"""
    sm = lambda k, logo, a, b, t, d, i: f"""<a class="st up d{i}" href="{k}.html">
<span class="top">{logo}<span class="tr"><span class="num" style="font-size: 23px">{a}</span><span class="cap" style="font-size: 13px">{b}</span></span></span>
<h2>{t}</h2>
<p>{d}</p>
<span class="go">Read the story</span>
</a>"""
    br = f'<span class="lg" style="gap: 12px">{im("sosro",34)}{im("unilever",36)}{im("giant",26)}</span>'
    return f"""<main class="main wk">
<div style="display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 28px">
<h1 style="font-size: clamp(30px, 3.05cqi, 44px); text-wrap: pretty">Six stories of setting direction, then making it happen</h1>
<p class="lead" style="max-width: 1080px; font-size: 17px">Each time I looked for the real problem, chose what to do first, and worked with people to deliver it. The cards show how in short, and each one opens the full steps.</p>
</div>
<div class="g3 big">
{big('sourdough','',lg('s16',32,S16T),'6 months','to a prototype','Sourdough: from an idea to a prototype','I wrote the whitepaper with the founder, took it to potential customers, hired a team of 4, and focused the first version on one blockchain ecosystem.',1)}
{big('andalin','k',lg('andalin',28),'50+','features launched','Andalin: 50+ features and 2 new products','I interviewed users, then led 25 people to let customers start with just an email and pay in the system. Together we grew monthly revenue at least fivefold.',2)}
{big('popbox','',lg('popbox',36),br,'','PopBox: three big brands, signed for the first time','Through cold emails and calls, I reached three brands no one in sales had contacted. I won them over with presentations and negotiated each deal.',3)}
</div>
<div class="g3 sm">
{sm('aiesec',lg('aiesec',18),'+30%','students placed abroad','AIESEC: 100 internships abroad','I led a team of 2. We found students through social media ads and word of mouth, and by cold selling to universities with programs abroad.',4)}
{sm('sejutacita',lg('sejutacita',48),'+30%','daily active users','SejutaCita: research that shaped the product','I led research with 15 students, turned the findings into key parts of the roadmap, then led the messaging features.',5)}
{sm('toastmasters',lg('toastmasters',48),'Distinguished','club award, 2019','Toastmasters: leading a speaking club','As president I set the goals, led the meetings and spoke for the club. The next year I advised the new leaders and helped them plan.',6)}
</div>
</main>"""


# ---------- stories
def svgw(vb, label, body):
    return f'<svg viewBox="{vb}" role="img" aria-label="{label}" style="display: block; width: 100%; height: auto; margin: auto" font-family="Plus Jakarta Sans, Helvetica Neue, Arial, sans-serif">{body}</svg>'


def t(x, y, s, txt, a="middle", w=700, c="#1b1a19"):
    return (
        f'<text x="{x}" y="{y}" font-size="{s}" font-weight="{w}" text-anchor="{a}" fill="{c}">{txt}</text>'
    )


def person(x, y, ok):
    return (
        f'<circle cx="{x}" cy="{y}" r="22" fill="#ffffff"></circle><circle cx="{x}" cy="{y-5}" r="6" fill="#1b1a19"></circle><path d="M{x-11} {y+12}a11 10 0 0 1 22 0z" fill="#1b1a19"></path>'
        + (
            f'<circle cx="{x+17}" cy="{y-16}" r="9" fill="#8f8b84"></circle><path d="M{x+13} {y-16}l3 3l5 -6" fill="none" stroke="#ffffff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"></path>'
            if ok
            else ""
        )
    )


G = {
    "sourdough": svgw(
        "0 0 280 268",
        "Three people, two of whom approve, share one wallet that works on several blockchains.",
        person(54, 34, 1)
        + person(140, 34, 1)
        + person(226, 34, 0)
        + f'<path d="M54 60v20h86M226 60v20h-86M140 60v36" fill="none" stroke="#1b1a19" stroke-width="2"></path>'
        + f'<rect x="62" y="96" width="156" height="48" rx="14" fill="#1b1a19"></rect>'
        + t(140, 126, 16, "One shared wallet", c="#ffffff")
        + f'<path d="M140 144v36M140 162h-90v18M140 162h90v18" fill="none" stroke="#1b1a19" stroke-width="2"></path>'
        + "".join(
            f'<rect x="{x}" y="180" width="76" height="38" rx="11" fill="#ffffff"></rect>'
            + t(x + 38, 204, 13, f"Chain {n}")
            for x, n in ((12, "A"), (102, "B"), (192, "C"))
        )
        + t(140, 246, 13.5, "Money moves only when", w=500, c="#595753")
        + t(140, 264, 13.5, "enough people approve", w=500, c="#595753"),
    ),
    "andalin": svgw(
        "0 0 280 262",
        "A customer journey in four steps: get started, get a quote, order, pay. Getting started and paying are marked as the places customers struggled.",
        '<path d="M24 28v178" stroke="#1b1a19" stroke-width="2"></path>'
        + "".join(
            (
                f'<circle cx="24" cy="{y}" r="13" fill="{"#8f8b84" if h else "#ffffff"}" stroke="#1b1a19" stroke-width="2"></circle>'
                + t(52, y + 6, 17, n, "start")
                + (
                    f'<rect x="160" y="{y-15}" width="116" height="30" rx="15" fill="#ffffff"></rect>'
                    + t(218, y + 5, 12.5, "hard to do")
                    if h
                    else ""
                )
            )
            for y, n, h in (
                (28, "Get started", 1),
                (87, "Get a quote", 0),
                (146, "Order", 0),
                (206, "Pay", 1),
            )
        )
        + t(0, 252, 13.5, "I led the work to fix the two hard steps.", "start", 500, "#595753"),
    ),
    "popbox": svgw(
        "0 0 280 216",
        "Bar comparison. An average month of revenue for the whole company is 100%. The extra revenue from the three deals is equal to 80% of that.",
        t(0, 14, 14, "An average month for PopBox", "start")
        + '<rect x="0" y="26" width="280" height="50" rx="12" fill="#1b1a19"></rect>'
        + t(16, 58, 20, "100%", "start", 800, "#ffffff")
        + t(0, 112, 14, "Total extra from all three deals", "start")
        + f'<rect class="bar" x="0" y="124" width="224" height="50" rx="12" fill="#8f8b84"></rect>'
        + t(16, 156, 20, "80%", "start", 800, "#1b1a19")
        + t(0, 204, 13, "Share of average monthly revenue", "start", 500, "#595753"),
    ),
    "aiesec": svgw(
        "0 0 280 268",
        "Column comparison of students placed on internships abroad. My year reached 100 students, 30% more than about 77 the year before.",
        '<rect x="26" y="77" width="92" height="141" rx="10" fill="#8f8b84"></rect><rect x="162" y="34" width="92" height="184" rx="10" fill="#1b1a19"></rect><path d="M10 219H270" stroke="#1b1a19" stroke-width="2"></path>'
        + t(72, 65, 17, "About 77")
        + t(208, 22, 17, "100 students")
        + t(208, 134, 20, "+30%", w=800, c="#ffffff")
        + t(72, 240, 13.5, "Year before", w=500, c="#595753")
        + t(208, 240, 13.5, "My year, 2016", w=500, c="#595753")
        + t(140, 262, 13, "Students placed on internships abroad", w=500, c="#595753"),
    ),
    "sejutacita": svgw(
        "0 0 280 268",
        "Interviews with 15 students fed the product roadmap.",
        "".join(
            f'<circle cx="{44+c*48}" cy="{20+q*42}" r="16" fill="#ffffff"></circle><circle cx="{44+c*48}" cy="{16+q*42}" r="4.500" fill="#1b1a19"></circle><path d="M{36+c*48} {29+q*42}a8 7 0 0 1 16 0z" fill="#1b1a19"></path>'
            for q in range(3)
            for c in range(5)
        )
        + t(140, 146, 13.5, "Research with 15 students", w=500, c="#595753")
        + '<path d="M140 158v24M133 175l7 8l7 -8" fill="none" stroke="#1b1a19" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"></path>'
        + '<rect x="52" y="194" width="176" height="48" rx="14" fill="#1b1a19"></rect>'
        + t(140, 224, 16, "Product roadmap", c="#ffffff"),
    ),
    "toastmasters": svgw(
        "0 0 280 226",
        "Two years in club leadership: president from 2018 to 2019, then adviser to the new leaders from 2019 to 2020. The club was recognized in both years.",
        '<path d="M26 28v116" stroke="#1b1a19" stroke-width="2"></path>'
        + "".join(
            f'<circle cx="26" cy="{y}" r="17" fill="#8f8b84"></circle><path d="M{18} {y}l6 6l10 -12" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"></path>'
            + t(58, y - 4, 17, a, "start")
            + t(58, y + 16, 13.5, b, "start", 500, "#595753")
            + f'<rect x="58" y="{y+27}" width="150" height="30" rx="15" fill="#ffffff"></rect>'
            + t(133, y + 47, 12.5, w)
            for y, a, b, w in (
                (26, "Club President", "2018 to 2019", "Recognized in 2019"),
                (144, "Adviser to new leaders", "2019 to 2020", "Recognized in 2020"),
            )
        ),
    ),
}
SD = {
    "sourdough": dict(
        logo=lg("s16", 36, S16T),
        name="Sourdough",
        role="Product Lead, S16 Research Ventures",
        when="2023 to 2025 · Team of 4",
        h="From an idea to a prototype in 6 months",
        lead="The vision was one safe place for people and teams to store, earn on and invest crypto held on several blockchains.",
        st=[
            ("4", "people hired: three engineers, one designer"),
            ("6 months", "from concept to a working prototype"),
            ("75%", "positive feedback from 5+ partners"),
        ],
        nx=("andalin", "Andalin"),
        extra=f'<a class="btn" style="padding: 0 10px; font-size: 15px; white-space: nowrap" href="assets/Sourdough-Whitepaper.pdf" download="Sourdough-Whitepaper.pdf" target="_blank" rel="noopener"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M9 2v9M5 7.500l4 4l4 -4M3 15.500h12" fill="none" stroke="currentColor" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"></path></svg>Download the whitepaper</a><p style="margin-top: -8px; font-size: 13px; text-align: center; color: #595753">PDF, 9 pages, 2025</p>',
    ),
    "andalin": dict(
        logo=lg("andalin", 34),
        name="Andalin",
        role="Product Owner, then Product Manager",
        when="2021 to 2023 · Led a team of 25",
        h="50+ features and 2 new products",
        lead="Andalin helps businesses in Indonesia ship goods in and out of the country.",
        st=[
            ("25", "people led"),
            ("50+", "features launched"),
            ("15%", "less operation time"),
            ("4.9 / 5", "customer rating"),
        ],
        nx=("popbox", "PopBox"),
        extra="",
    ),
    "popbox": dict(
        logo=lg("popbox", 44),
        name="PopBox",
        role="Business Development Associate",
        when="2019 to 2020",
        h="Three big brands, signed for the first time",
        hs="clamp(30px, 3.15cqi, 46px)",
        lead="PopBox runs smart parcel lockers in Indonesia, and also earns money from advertising.",
        st=[
            ("3", "major brands signed"),
            ("30+", "train stations with brand activations"),
            ("120%", "more impressions traced to them"),
            ("4", "new partners or customers"),
        ],
        nx=("aiesec", "AIESEC"),
        extra="",
    ),
    "aiesec": dict(
        logo=lg("aiesec", 20),
        name="AIESEC",
        role="Project organizer, then Manager of Program and Sales, External Relations and Business Development",
        when="2015 to 2016 · Jakarta",
        h="100 internships abroad, up 30% in a year",
        hs="clamp(30px, 3.15cqi, 46px)",
        lead="AIESEC is a global community run by young people. It helps them grow as leaders through experiences abroad.",
        st=[
            ("100", "students placed abroad"),
            ("+30%", "compared with the year before"),
            ("USD 6,000", "from program sales"),
            ("20+", "small businesses in one project"),
        ],
        nx=("sejutacita", "SejutaCita"),
        extra="",
    ),
    "sejutacita": dict(
        logo=lg("sejutacita", 44),
        name="SejutaCita",
        role="Product Associate",
        when="October 2020 to March 2021",
        h="Research that shaped the product",
        lead="SejutaCita helped young Indonesians find scholarships, internships, competitions and classes. It is now called Dealls.",
        st=[
            ("+30%", "daily active users"),
            ("+25%", "user acquisition"),
            ("15", "students in the research"),
            ("6 months", "in the role"),
        ],
        nx=("toastmasters", "Toastmasters"),
        extra="",
    ),
    "toastmasters": dict(
        logo=lg("toastmasters", 48),
        name="Toastmasters",
        role="Club President, then adviser",
        when="2018 to 2020 · Jakarta",
        h="Leading a speaking club to an award",
        hs="clamp(30px, 3.4cqi, 49px)",
        lead="Toastmasters International is a worldwide nonprofit. In its local clubs, people practice public speaking and leadership.",
        st=[
            ("2 years", "in club leadership"),
            ("2019", "Distinguished club award, as president"),
            ("2020", "recognized again, as adviser"),
        ],
        nx=("help", "How I can help"),
        extra="",
    ),
}
HOW = {
    "sourdough": (
        "Teams that hold crypto on several blockchains had to set up their shared wallet again on each one, and repeat every later change. Our answer was one shared wallet that moves money only when enough people approve.",
        [
            (
                "Set the direction",
                "I wrote the whitepaper with the founder. It sets out a secure way to approve actions across blockchains.",
            ),
            (
                "Took it to customers",
                "I used the whitepaper to get early feedback from at least five potential customers.",
            ),
            (
                "Built the team",
                "I set the hiring criteria, hired three engineers and one designer, and wrote a playbook for new people.",
            ),
            (
                "Cut the scope",
                "We wanted email login and Ethereum too. Neither was technically possible yet, so we built for one ecosystem, Cosmos.",
            ),
            (
                "Kept delivery on track",
                "I planned the roadmap and ran regular team routines and delivery checkpoints.",
            ),
            (
                "Tested and improved",
                "We tested the prototype with partners, then used what they told us to improve the core features.",
            ),
        ],
        [
            "The team delivered a working prototype on time, in 6 months.",
            "We put it on a real web address in a testing environment. It was not a public launch.",
            "Feedback from at least five partners was 75% positive.",
            "Our shared wallet prototype ran on Cosmos only. The whitepaper describes a wider protocol for approving actions across blockchains, which also covers Ethereum.",
        ],
    ),
    "andalin": (
        "Businesses came to Andalin to ship goods, but two steps held them back: getting started, and paying.",
        [
            (
                "Asked the users",
                "I interviewed users to see where they struggled. Getting started and paying stood out.",
            ),
            (
                "Chose what to fix first",
                "I made those two steps the priority, and got the whole team working on them.",
            ),
            (
                "Made it easier to start",
                "Customers used to send many documents first. We let them sign up with just an email, and moved identity checks to their first transaction.",
            ),
            (
                "Put payment in the system",
                "Customers could pay inside the product. We also improved ordering, quotes and how revenue is recorded.",
            ),
            (
                "Led across teams",
                "I led 25 people, and worked with company leaders, sales, marketing and technology to launch.",
            ),
            (
                "Proved it was secure",
                "I started and led the work to certify the system to ISO 27001, an international security standard.",
            ),
        ],
        [
            "Monthly revenue grew at least fivefold while I was there. That was a team result.",
            "The shipping system served hundreds of corporate clients and cut operation time by 15%.",
            "ISO 27001 came through within 6 months, ahead of schedule.",
            "Freightsight, a logistics news site we launched, reached thousands of users in 3 months.",
        ],
    ),
    "popbox": (
        "PopBox sold advertising, but no one in sales or business development had approached Sosro, Unilever or Giant.",
        [
            ("Made the first approach", "I reached all three brands through cold emails and calls."),
            ("Made the case", "I presented why they should advertise with PopBox, and won them over."),
            ("Agreed the price", "I negotiated the price with each brand and closed all three deals."),
            ("Looked after the customers", "I managed the three relationships after they signed."),
            (
                "Took brands to the crowds",
                "I ran activations for the three brands at 30+ commuter train stations across Greater Jakarta.",
            ),
        ],
        [
            "In total, the three deals brought in extra revenue equal to 80% of what the company made in an average month.",
            "The station activations raised the impressions we could trace to them by 120%, and brought in 4 new partners or customers.",
        ],
    ),
    "aiesec": (
        "AIESEC needed to place more students on internships abroad, and to earn the money that keeps its programs running.",
        [
            (
                "Started with a national project",
                "I helped manage a two-month entrepreneurship project with 20+ small and medium businesses, and built relationships with well-known startups and companies.",
            ),
            ("Gave the businesses a stage", "We held a fair for them at BINUS, my university in Jakarta."),
            (
                "Reached students directly",
                "As manager of the exchange program, I led a team of 2. We used social media ads and word of mouth to find students.",
            ),
            (
                "Sold through universities",
                "We also approached universities that already had programs abroad, with cold selling.",
            ),
        ],
        [
            "100 students secured internships abroad, 30% more than the year before.",
            "Students who went abroad paid for the program. Those sales brought in USD 6,000, which helped AIESEC develop its programs and support more students.",
        ],
    ),
    "sejutacita": (
        "SejutaCita needed to know what to build next for students, based on evidence instead of guesses.",
        [
            (
                "Led the research",
                "I led research with 15 students. The business intelligence team helped with interviews and product data.",
            ),
            ("Turned it into a plan", "I used what we learned to define key parts of the product roadmap."),
            (
                "Led the build",
                "I led the messaging features, which let students ask about events, and let organizers write to students.",
            ),
        ],
        [
            "Daily active users, the people who use the product each day, rose by 30% with the messaging features.",
            "User acquisition, the number of new people joining, rose by 25% with help from the research.",
            "I then moved to Andalin as Product Owner, and later led a team of 25.",
        ],
    ),
    "toastmasters": (
        "As president I was responsible for how the whole club ran. The next year, my job was to help new leaders do the same.",
        [
            ("Set the goals", "I set short-term and long-term goals for the club."),
            ("Led the meetings", "I chaired club meetings and guided how members learned."),
            ("Spoke for the club", "I represented it on the area and district councils."),
            ("Found the next leaders", "The year after, I chaired the committee that nominated them."),
            ("Helped them plan", "I helped prepare the club’s success plan for the year."),
            ("Stayed on as adviser", "I guided the new president and advised the club officers."),
        ],
        [
            "The club earned a Distinguished award in 2019. Toastmasters gives it to clubs that meet its yearly goals.",
            "I then helped the new team earn recognition in 2020.",
        ],
    ),
}


def story(k):
    d = SD[k]
    pr, st, rs = HOW[k]
    brands = (
        f'<div style="display: flex; align-items: center; justify-content: space-between; gap: 18px; padding: 16px 0">{im("sosro",66)}{im("unilever",70)}{im("giant",54)}</div>'
        if k == "popbox"
        else ""
    )
    if brands:
        brands = f'<div><p style="margin-bottom: 8px; font-size: 14px; font-weight: 700">Brands I signed</p><div style="display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 12px 18px; background: #ffffff; border-radius: 16px">{im("sosro",42)}{im("unilever",44)}{im("giant",34)}</div></div>'
    return f"""<main class="main sy">
<aside class="panel up">
{d['logo']}
<div>
<p style="font-size: 26px; line-height: 1.1; font-weight: 800; letter-spacing: -0.03em">{d['name']}</p>
<p style="margin-top: 6px; font-size: 15px; line-height: 1.4; color: #595753">{d['role']}<br>{d['when']}</p>
</div>
{G[k]}
{d['extra']}{brands}
</aside>
<div>
<h1 class="up d1" style="font-size: {d.get('hs','clamp(32px, 3.6cqi, 52px)')}">{d['h']}</h1>
<p class="lead up d1">{d['lead']}</p>
<div class="stats up d2">
{chr(10).join(f'<div><span class="num">{a}</span><span class="cap">{b}</span></div>' for a,b in d['st'])}
</div>
<section class="up d3"><h2>{'The job' if k=='toastmasters' else 'The problem'}</h2><p>{pr}</p></section>
<section class="up d3"><h2>How I did it</h2>
<ol class="how n{len(st)}">
{chr(10).join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in st)}
</ol></section>
<section class="up d4"><h2>The result</h2><ul class="res">{''.join(f'<li>{x}</li>' for x in rs)}</ul></section>
</div>
</main>"""


# ---------- help
def help_():
    c = lambda i, n, o, lo, pb, li, a, b, k, go: f"""<article class="rw up d{i}">
<div><h2>{n}</h2><p class="say">{o}</p></div>
<div><div class="co">{lo}</div><span class="lb">The problem</span><p class="pb">{pb}</p></div>
<div><span class="lb">What I did</span><ol class="hw">{''.join(f'<li>{x}</li>' for x in li)}</ol></div>
<div><span class="lb">The result</span><span class="num">{a}</span><span class="cap">{b}</span><a class="go" href="{k}.html">{go}</a></div>
</article>"""
    return f"""<main class="main hp">
<div>
<h1 class="up">Four ways I can help your team</h1>
<p class="lead up" style="margin-top: 8px">Each one comes with a real example: the problem, what I did, and the result.</p>
</div>
<div class="rows">
<div class="hd" aria-hidden="true"><span>How I can help</span><span>The problem</span><span>What I did</span><span>The result</span></div>
{c(1,'Strategy','I turn an open idea into a clear plan.',im('s16',28),'Teams holding crypto on several blockchains had to set up their shared wallet again on each one.',['Wrote a whitepaper with the founder, to agree on what to build and why.','Took it to at least five potential customers for early feedback.','Focused the first version on one blockchain ecosystem, so the team could deliver it.'],'6 months','to a working prototype','sourdough','Sourdough story')}
{c(2,'Product','I find where users struggle, then lead the team that fixes it.',im('andalin',22),'Businesses came to Andalin to ship goods, but getting started and paying held them back.',['Interviewed users to see where they struggled.','Made getting started and paying the top priority.','Led 25 people to launch sign-up with just an email, and payment inside the system.'],'5x+','growth in monthly revenue, as a team','andalin','Andalin story')}
{c(3,'Business development','I win customers no one has approached yet.',im('popbox',32),'PopBox sold advertising, but no one in sales had approached Sosro, Unilever or Giant.',['Reached all three brands through cold emails and calls.','Presented why they should advertise with PopBox, then negotiated the price.','Looked after all three relationships once they signed.'],'3','major brands signed for the first time','popbox','PopBox story')}
{c(4,'Operations','I run a program day to day and help it grow.',im('aiesec',17),'AIESEC needed to place more students on internships abroad.',['Ran the student exchange program with a team of 2.','Found students through social media ads and word of mouth.','Approached universities that already had programs abroad, with cold selling.'],'+30%','students placed abroad','aiesec','AIESEC story')}
</div>
</main>"""


# ---------- recommendations
# Real quotes only, in the person's exact words, and only once they have agreed to be quoted.
# While this list is empty the live site has no Recommendations page. Add one like this:
#     {"quote": "...", "name": "...", "title": "Job title, Company", "how": "We worked together at ..."},
# Excerpts in each person's exact words, from the LinkedIn recommendations Rafi received.
QUOTES = [
    {"quote": "He knows how to manage expectations. His calmness and politeness in communicating is one of his strengths.", "name": "Ivhan Famly Gunawan", "title": "Co-Founder & CTO, Andalin", "how": "Was my mentor"},
    {"quote": "His exemplary communication skills greatly benefit both the team and the company, as he adeptly connects stakeholders, customers, and our team to achieve a unified understanding.", "name": "Juliana Putri", "title": "Product Designer", "how": "Worked with me on the same team at Andalin"},
    {"quote": "His impressive sense of diplomacy allowed him to quickly grasp our needs and to bridge between different and often times demanding stakeholders, which proved invaluable in product development.", "name": "Deniza Ariani", "title": "Contracts Management and Legal Counsel", "how": "Worked with me at Andalin, from the legal team"},
    {"quote": "Rafi has a knack for breaking down complex problems and keeping everyone aligned. I’d gladly recommend him to any team looking for a passionate and reliable product leader.", "name": "Miftahul Arifin", "title": "Senior Backend Engineer", "how": "Worked with me on the same team at S16 Research Ventures"},
]
# Empty cards that show the layout. They appear only in the private preview.
SAMPLE_QUOTES = [
    {"quote": "A manager’s words go here: two or three sentences on how you lead work and make decisions.", "name": "Manager’s name", "title": "Job title, company", "how": "Managed me at this company"},
    {"quote": "A teammate’s words go here: two or three sentences on what it was like to build something with you.", "name": "Teammate’s name", "title": "Job title, company", "how": "Worked in my team"},
    {"quote": "A partner’s or client’s words go here: two or three sentences on what you delivered for them.", "name": "Partner’s name", "title": "Job title, company", "how": "Was a partner or client"},
]


def recommendations():
    sample = not QUOTES
    note = '<p class="note up d1">Sample layout. No real recommendation has been added yet.</p>' if sample else ""
    cards = "\n".join(
        f"""<figure class="qt {"me" if i % 2 == 0 else "yo"}" style="animation-delay: {0.2 + i * 0.35:.2f}s">
<blockquote><p>{escape(q["quote"])}</p></blockquote>
<figcaption><b>{escape(q["name"])}</b>, {escape(q["title"])}<span>{escape(q["how"])}</span></figcaption>
</figure>"""
        for i, q in enumerate(SAMPLE_QUOTES if sample else QUOTES)
    )
    return f"""<main class="main rc">
<div class="intro">
<h1 class="up">What it’s like to work with me</h1>
<p class="lead up d1">In the words of people I have worked with. <a href="{L}/details/recommendations/" target="_blank" rel="noopener">See my LinkedIn</a></p>
{note}
</div>
<div class="qts">
{cards}
</div>
</main>"""


# ---------- trading
def chart(phone=False):
    """The phone version is narrower, with its labels under the lines, so the words stay readable."""
    d = [
        (150, 132, 158, 124),
        (132, 140, 146, 122),
        (140, 118, 144, 110),
        (118, 126, 132, 108),
        (126, 150, 156, 120),
        (150, 160, 168, 144),
        (160, 146, 166, 138),
        (146, 152, 160, 140),
        (152, 170, 178, 146),
        (170, 162, 176, 154),
        (162, 176, 182, 158),
        (176, 158, 180, 150),
        (158, 164, 172, 148),
        (164, 150, 168, 142),
    ]
    Y = lambda v: round((v - 104) * 2.9 + 14)
    en, sl = Y(160), Y(194)
    step, half, left = (22, 7, 14) if phone else (32, 10, 26)
    s = ""
    for i, c4 in enumerate(d):
        o, c, lo, hi = map(Y, c4)
        x = left + i * step
        s += f'<g class="cd" style="animation-delay: {0.25+i*0.06:.2f}s"><path d="M{x} {hi}V{lo}" stroke="#1b1a19" stroke-width="2.500"></path><rect x="{x-half}" y="{min(o,c)}" width="{2*half}" height="{max(abs(o-c),4)}" rx="4" fill="{"#ffffff" if c<o else "#1b1a19"}" stroke="#1b1a19" stroke-width="2.500"></rect></g>'
    label = "Illustration of a price chart. A line marks where I enter, and a second line below it marks the stop-loss, which closes the trade."
    if phone:
        return svgw(
            "0 6 320 344",
            label,
            f'<rect x="130" y="{en}" width="190" height="{sl-en}" fill="#8f8b84" opacity="0.18"></rect><path d="M102 {en}H320" stroke="#1b1a19" stroke-width="2.500"></path><path d="M130 {sl}H320" stroke="#8f8b84" stroke-width="4" stroke-dasharray="9 7"></path>'
            + s
            + t(2, en + 11, 15, "I enter here", "start")
            + t(320, sl + 24, 15, "Stop-loss closes the trade", "end")
            + t(320, sl + 46, 14, "My limit is set before I enter", "end", 500, "#595753"),
        )
    return svgw(
        "14 6 578 306",
        label,
        f'<rect x="196" y="{en}" width="268" height="{sl-en}" fill="#8f8b84" opacity="0.18"></rect><path d="M196 {en}H464" stroke="#1b1a19" stroke-width="2.500"></path><path d="M196 {sl}H464" stroke="#8f8b84" stroke-width="4" stroke-dasharray="9 7"></path>'
        + s
        + t(474, en + 6, 18, "I enter here", "start")
        + t(474, sl + 2, 18, "Stop-loss", "start")
        + t(474, sl + 21, 14, "closes the trade", "start", 500, "#595753")
        + t(196, sl + 26, 15, "My limit is set before I enter", "start", 500, "#595753"),
    )


def trading():
    return f"""<main class="main td">
<div class="tx">
<h1 class="up">I trade with rules, not guesses</h1>
<p class="lead up d1">I have traded and invested my own capital since August 2025, building my knowledge from zero. I’m early in this work, and happy to walk through my process.</p>
<p class="up d3"><b>What I bring from Web3:</b> two years at S16, a Web3 fund and validator, leading a product for keeping shared crypto wallets safe. <a href="sourdough.html" style="font-weight: 700; text-underline-offset: 4px">Read the story</a></p>
</div>
<figure class="panel ch up d1" style="margin: 0; justify-content: center; gap: 18px">
<div class="wide-chart">{chart()}</div>
<div class="phone-chart">{chart(phone=True)}</div>
<figcaption style="font-size: 13px; color: #595753">An illustration of my process, not a real trade.</figcaption>
</figure>
<div class="r4">
<div class="up d2"><span class="n">1</span><h2>Read the chart</h2><p>I day trade, because it suits my risk tolerance. Price charts help me decide when to enter and exit.</p></div>
<div class="up d3"><span class="n">2</span><h2>Always set a stop-loss</h2><p>Every trade has an order that closes it at a set price if it goes against me.</p></div>
<div class="up d4"><span class="n">3</span><h2>Stop at 2 trades or a 1.5% loss</h2><p>When I reach either one, I’m done for the day. The 1.5% is measured on my whole account.</p></div>
<div class="up d5"><span class="n">4</span><h2>Judge the decision</h2><p>Less is more. I trade less, wait longer, and judge the quality of my decisions, not the number.</p></div>
</div>
</main>"""


# ---------- about
def about():
    TL = [
        (
            '<svg width="34" height="28" viewBox="0 0 34 28" aria-hidden="true"><path d="M6 5v20M17 2v18M28 6v19" stroke="#1b1a19" stroke-width="2"></path><rect x="2" y="10" width="8" height="11" rx="2" fill="#ffffff" stroke="#1b1a19" stroke-width="2"></rect><rect x="13" y="5" width="8" height="11" rx="2" fill="#1b1a19"></rect><rect x="24" y="10" width="8" height="10" rx="2" fill="#ffffff" stroke="#1b1a19" stroke-width="2"></rect></svg>',
            "Independent crypto trader and investor",
            "Self-employed",
            "2025 to now",
        ),
        (im("s16", 26), "Product Lead", "S16 Research Ventures", "2023 to 2025"),
        (im("andalin", 16), "Product Owner, then Product Manager", "Andalin", "2021 to 2023"),
        (im("sejutacita", 36), "Product Associate", "SejutaCita", "2020 to 2021"),
        (im("popbox", 30), "Business Development Associate", "PopBox Asia", "2019 to 2020"),
        (im("toastmasters", 36), "Club President", "Toastmasters International", "2018 to 2019"),
        (
            im("itdc", 27),
            "Investment and Marketing Intern",
            "Injourney Tourism Development (ITDC)",
            "2017 to 2018",
        ),
        (im("aiesec", 11), "Manager of Program and Sales", "AIESEC", "2016"),
    ]
    return f"""<main class="main ab">
<div style="display: flex; flex-direction: column; justify-content: center; gap: 15px">
<h1 class="up">Most of my work has started with something new</h1>
<p class="lead up d1">A product, a partnership or a team. I started in student programs and business development, then moved into product. Since then I have led a 25-person team and built a Web3 product team from zero.</p>
<p class="up d1">The job titles changed, but the work was similar: understand the problem, bring the right people together and get something launched. I’m looking for the next team to build with, in any industry.</p>
<div class="ed up d2">
<div><span class="wh">Online course, MITx on edX</span><h2>Becoming an Entrepreneur</h2>From the Massachusetts Institute of Technology’s online program.</div>
<div><span class="wh">Degree</span><h2>Bachelor of International Relations</h2>Universitas Bina Nusantara, Jakarta.</div>
<div><span class="wh">More courses</span><h2>Product and leadership</h2>McKinsey Product Academy, and Leadership for Product Managers.</div>
<div><span class="wh">Beyond work</span><h2>Languages and volleyball</h2>Fluent Indonesian and English, limited working French. National high school volleyball champion.</div>
</div>
</div>
<aside class="panel up d1" style="padding: 24px 28px">
<ol class="tl" aria-label="Career timeline">
{chr(10).join(f'<li class="up d{min(i+1,6)}"><span class="dot">{a}</span><span><b>{b}</b><br><span style="color: #595753">{c}</span></span><span class="yr">{y}</span></li>' for i,(a,b,c,y) in enumerate(TL))}
</ol>
</aside>
</main>"""


# ---------- contact
def contact():
    return f"""<main class="main ct">
<div style="display: flex; flex-direction: column; justify-content: center">
<h1 class="up" style="font-size: clamp(36px, 4.6cqi, 64px)">Have a role or a project in mind?</h1>
<p class="lead up d1" style="margin-top: 16px; max-width: 520px">Tell me what you are working on, even if it is still a rough idea. One or two lines are enough to start.</p>
<div class="up d2" style="margin-top: 24px"><a class="btn" href="{L}" target="_blank" rel="noopener">Message me on LinkedIn</a></div>
<div class="fc up d3">
<div><h2>Available</h2>I can start immediately.</div>
<div><h2>Where</h2>Based in Jakarta. Open to remote work and relocation.</div>
<div><h2>Roles</h2>Product, business development, operations, strategy and crypto trading.</div>
</div>
</div>
<div class="bb" role="group" aria-label="Examples of what you could write to me about">
<p class="me" style="animation-delay: .3s">Hi! What are you working on?</p>
<p class="yo" style="animation-delay: .8s">We have an idea and need someone to launch it.</p>
<p class="yo" style="animation-delay: 1.3s">We want to win our first big customers.</p>
<p class="yo" style="animation-delay: 1.8s">Our daily operations need fixing.</p>
<p class="me" style="animation-delay: 2.4s">Those are my favorite kinds of problems. Let’s talk.</p>
</div>
</main>"""
