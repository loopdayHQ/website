"""
Build the SEO one-pagers: /features, /pricing, /faq, /about and /press (no dependencies, Python 3 only).

The copy lives in this file. Edit it here, then run from the site root:
    python3 tools/build_pages.py   (then ./bump.sh)

House rules for the copy: every title and H1 says "Loopday"; no "AI", no "log", weights in lb,
no em dashes or exclamation marks, and nothing the app doesn't do.
"""
import html
from pathlib import Path

import site_parts as site
from site_parts import EMAIL, SITE, STORE, STORE_BUTTON

ROOT = Path(__file__).resolve().parent.parent

PRICE_LINE = "Free to download, with a 7-day free trial. Then $59 a year or $19 a month, or $199 once."


def cta(heading, text=""):
    return f"""  <section class="page-cta">
    <h2 class="h2">{heading}</h2>
    {f'<p>{text}</p>' if text else ''}
    {STORE_BUTTON}
  </section>"""


# ---------------------------------------------------------------- features
# One idea per chapter, each staged differently: a full phone (Plan), a working Adjust today sheet (Adapt),
# a full-bleed photo (Guide), no phone at all (Rest), a close-up with a chart that draws once (Progress).

def specs(rows):
    items = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows)
    return f'<dl class="ch__specs">{items}</dl>'


def chapter_copy(num, h, p, rows):
    return f"""<div class="ch__copy">
        <p class="ch__num">{num}</p>
        <h2 class="ch__title">{h}</h2>
        <p class="ch__text">{p}</p>
        {specs(rows)}
      </div>"""


def chip_group(label, name, options, selected):
    btns = "".join(
        f'<button type="button" class="sheet__opt{" is-on" if o == selected else ""}" data-group="{name}" data-value="{o}" aria-pressed="{"true" if o == selected else "false"}">{o}</button>'
        for o in options
    )
    return f'<div class="sheet__group" role="group" aria-label="{label}"><p>{label}</p><div class="sheet__opts">{btns}</div></div>'


def features_body():
    plan = f"""  <section class="ch ch--plan" id="plan" aria-labelledby="plan-h">
    <div class="ch__panel">
      {chapter_copy("01", "A plan built around your week.",
          "Tell Loopday your goal, your experience, the days you can train and how long you have. "
          "It builds a plan that runs in weeks, with each session sized to fit.",
          [("Built from", "Goal, days, time, equipment, experience"), ("Where", "Gym, home or both"),
           ("Runs in", "Weeks, with weights that rise as you get stronger")]).replace('<h2 class="ch__title">', '<h2 class="ch__title" id="plan-h">')}
      <div class="ch__stage ch__stage--phone">
        <div class="phone phone--ch"><div class="phone__screen"><img src="../assets/screens/plan.webp" alt="Loopday plan: 4 days a week, 45 minutes, at the gym, week 1 of 12" width="603" height="1311"></div></div>
      </div>
    </div>
  </section>"""

    adapt = f"""  <section class="ch ch--adapt" id="adapt" aria-labelledby="adapt-h">
    <div class="ch__panel">
      {chapter_copy("02", "Short on time? Today reshapes to fit.",
          "Open Adjust today and set the time you have, where you are and how you feel. Loopday rebuilds the session to match.",
          [("Time", "20, 30, 45 or 60 min"), ("Where", "At the gym or at home"), ("Effort", "Lighter, my usual or heavier")]).replace('<h2 class="ch__title">', '<h2 class="ch__title" id="adapt-h">')}
      <div class="ch__stage ch__stage--sheet">
        <img class="sheet__bg" src="../assets/screens/home.webp" alt="" loading="lazy">
        <div class="sheet" id="sheet">
          <div class="sheet__grab" aria-hidden="true"></div>
          <div class="sheet__head"><h3>Adjust today</h3><span class="sheet__x" aria-hidden="true"></span></div>
          {chip_group("Time", "time", ["20 min", "30 min", "45 min", "60 min"], "45 min")}
          {chip_group("Where", "where", ["At the gym", "At home"], "At the gym")}
          {chip_group("Effort", "effort", ["Lighter", "My usual", "Heavier"], "My usual")}
          <div class="sheet__cta" aria-hidden="true">Update today</div>
        </div>
        <p class="sheet__result" aria-live="polite"><span>Today</span> <b id="sheetResult">45 min · At the gym · My usual</b></p>
      </div>
    </div>
  </section>"""

    guide = f"""  <section class="ch ch--photo ch--guide" id="guide" aria-labelledby="guide-h">
    <img class="ch__photo" src="../assets/img/squat-wide.webp" alt="A woman holding a dumbbell in a goblet squat in a grey studio" loading="lazy">
    <div class="ch__inner wrap">
      {chapter_copy("03", "Every set, shown as you lift.",
          "Each move has a video, with the reps and weight for every set on screen. Big numbers and one tap per set, so you can follow along mid-workout.",
          [("Every move", "A video, with reps and weight"), ("Every set", "One tap when it's done")]).replace('<h2 class="ch__title">', '<h2 class="ch__title" id="guide-h">')}
      <div class="ch__float">
        <div class="phone phone--guide"><div class="phone__screen"><img src="../assets/screens/player.webp" alt="Workout player showing incline dumbbell press, set 1 of 3" width="603" height="1311" loading="lazy"></div></div>
        <div class="setrow" aria-hidden="true"><span class="setrow__n">Set 1 of 3</span><b>10 × 55 lb</b><i class="setrow__check"></i></div>
      </div>
    </div>
  </section>"""

    rest = f"""  <section class="ch ch--photo ch--rest" id="rest" aria-labelledby="rest-h">
    <img class="ch__photo" src="../assets/img/seated-press.webp" alt="" loading="lazy">
    <div class="ch__inner ch__inner--center wrap">
      <p class="ch__num">04</p>
      <h2 class="ch__title" id="rest-h">Rest, and we keep count.</h2>
      <p class="ch__text">Between sets, a Live Activity counts down your rest on the lock screen and shows what's next.</p>
      <div class="la" role="img" aria-label="Live Activity: resting, 1 minute, next set 2 of 3, 10 by 55 lb">
        <div class="la__top"><span>Resting</span><span>Exercise 1 of 6</span></div>
        <div class="la__num" id="laNum">1:00</div>
        <div class="la__bar"><i id="laBar"></i></div>
        <div class="la__foot">
          <div><strong>Incline dumbbell press</strong><span>Next: set 2 of 3 · 10 × 55 lb</span></div>
          <div class="la__btns"><span>+15 s</span><span class="is-light">Skip</span></div>
        </div>
      </div>
    </div>
  </section>"""

    progress = f"""  <section class="ch ch--progress" id="progress" aria-labelledby="progress-h">
    <div class="ch__panel">
      {chapter_copy("05", "See the lift go up.",
          "Each set shows what you lifted last time, so you know what to beat. Every lift keeps its own line, so you can see it climb.",
          [("Each set", "Shows what you lifted last time"), ("Each lift", "Its own line"), ("Body weight", "Add it to see the trend")]).replace('<h2 class="ch__title">', '<h2 class="ch__title" id="progress-h">')}
      <div class="ch__stage ch__stage--macro">
        <div class="phone phone--macro"><div class="phone__screen"><img src="../assets/screens/progress.webp" alt="Loopday progress screen with body weight and strength per lift" width="603" height="1311" loading="lazy"></div></div>
        <div class="lift" id="lift">
          <div class="lift__head">
            <div><span class="lift__name">Incline dumbbell press</span><p class="lift__up">Up 5 lb from last week</p></div>
            <strong>55<small>lb</small></strong>
          </div>
          <svg viewBox="-6 0 412 120" aria-hidden="true">
            <path class="lift__grid" d="M0 30H400M0 60H400M0 90H400"/>
            <path class="lift__line" pathLength="1" d="M4 104 C 60 102, 80 92, 120 88 S 190 80, 220 68 S 290 60, 320 44 S 370 28, 396 22"/>
            <circle class="lift__dot" cx="396" cy="22" r="5"/>
          </svg>
          <div class="lift__foot"><span>Week 1</span><span>Week 6</span></div>
        </div>
      </div>
    </div>
  </section>"""

    more = "\n".join(
        f'      <article class="mcard"><div class="mcard__vis mcard__vis--{key}" aria-hidden="true">{vis}</div><h3>{h}</h3><p>{p}</p></article>'
        for key, vis, h, p in FEATURES_MORE
    )

    return f"""  <header class="fhero">
    <p class="ch__num">Features</p>
    <h1 class="display fhero__h1">Loopday fits training into the week you have.</h1>
    <p class="fhero__lede">It plans your week, reshapes today when your day changes, and guides you through every set.</p>
  </header>
{plan}
{adapt}
{guide}
{rest}
{progress}
  <section class="more" aria-labelledby="more-h">
    <h2 class="sec__title" id="more-h">Also in Loopday</h2>
    <div class="more__grid">
{more}
    </div>
  </section>
  <section class="fcta" aria-labelledby="fcta-h">
    <div class="fcta__copy">
      <h2 class="ch__title" id="fcta-h">Try Loopday free for 7 days.</h2>
      <p>Then $59 a year, $19 a month or $199 once. <a href="../pricing/">See pricing</a></p>
      {STORE_BUTTON}
    </div>
    <img class="fcta__photo" src="../assets/img/bench.webp" alt="A man pressing dumbbells on an incline bench" loading="lazy">
  </section>
{FEATURES_JS}"""


FEATURES_MORE = [
    ("where", '<span class="mpill is-on">At the gym</span><span class="mpill">At home</span>',
     "Gym or home", "Choose the gym or home in your plan, and change it for any single day."),
    ("video", '<img src="../assets/img/bench.webp" alt="" loading="lazy"><span class="mplay"></span><span class="mvid">Incline dumbbell press</span>',
     "Good for beginners", "Your plan is built from your goals, schedule, equipment and experience, and every move has a video."),
    ("iphone", '<span class="phone phone--mini"><span class="phone__screen"><img src="../assets/screens/home.webp" alt="" loading="lazy"></span></span>',
     "No watch needed", "Loopday runs on iPhone with iOS 16.4 or later. You don't need an Apple Watch."),
    ("health", '<span class="mrow"><span class="mheart"><svg viewBox="0 0 24 24"><path d="M12 20.5s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.6a4.3 4.3 0 0 1 7.5 2.7c0 5.6-7.5 10.2-7.5 10.2z"/></svg></span><span>Apple Health</span><span class="mswitch"></span></span><span class="mlabel">Optional</span>',
     "Apple Health, if you want it", "Connecting Apple Health is optional. Loopday works without it."),
]

FEATURES_JS = """<script>
(() => {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const seen = (el, fn, t = 0.45) => {
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { fn(); io.disconnect(); } }), { threshold: t });
    io.observe(el);
  };

  /* 02 Adapt: a working Adjust today sheet. Plays one change on first view, then it's yours. */
  const sheet = document.getElementById("sheet");
  const out = document.getElementById("sheetResult");
  const pick = (group, value) => {
    sheet.querySelectorAll(`[data-group="${group}"]`).forEach((b) => {
      const on = b.dataset.value === value;
      b.classList.toggle("is-on", on);
      b.setAttribute("aria-pressed", on);
    });
    const v = (g) => sheet.querySelector(`[data-group="${g}"].is-on`).dataset.value;
    out.classList.remove("is-new"); void out.offsetWidth;
    out.textContent = `${v("time")} · ${v("where")} · ${v("effort")}`;
    out.classList.add("is-new");
  };
  let touched = false;
  sheet.addEventListener("click", (e) => {
    const b = e.target.closest(".sheet__opt"); if (!b) return;
    touched = true; pick(b.dataset.group, b.dataset.value);
  });
  if (!reduce) seen(sheet, () => {
    setTimeout(() => { if (!touched) pick("time", "30 min"); }, 700);
    setTimeout(() => { if (!touched) pick("where", "At home"); }, 1500);
  });

  /* 04 Rest: the countdown ticks */
  const num = document.getElementById("laNum");
  const bar = document.getElementById("laBar");
  let left = 60;
  const fmt = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
  const tick = () => { num.textContent = fmt(left); bar.style.width = `${(left / 60) * 100}%`; left = left <= 0 ? 60 : left - 1; };
  tick();
  if (!reduce) setInterval(tick, 1000);

  /* 05 Progress: the line draws once */
  const lift = document.getElementById("lift");
  if (reduce) lift.classList.add("is-drawn"); else seen(lift, () => lift.classList.add("is-drawn"), 0.6);
})();
</script>"""


# ---------------------------------------------------------------- pricing
# Same language as /features: a panel with a phone, one working control (the plan picker), one motion
# (the free-week line draws once), spec rows for the fine print.

PLANS = [
    # key, name, price, per, sub, tag, note (shown under the picker for the selected plan)
    ("yearly", "Yearly", "$59", "a year", "$4.92 a month", "Save 74%",
     "Billed $59 once a year. Renews each year until you cancel."),
    ("monthly", "Monthly", "$19", "a month", "Billed monthly", "",
     "Billed $19 every month. Renews each month until you cancel."),
    ("lifetime", "Lifetime", "$199", "once", "Pay once", "",
     "One payment of $199. No renewals."),
]

INCLUDED = [
    "A weekly plan built around your days",
    "Adjust today for time, place and effort",
    "A video for every move",
    "Reps and weight for every set",
    "A rest timer on your lock screen",
    "Progress for every lift",
]

TRIAL = [
    ("Today", "Start free", "Download Loopday and start your 7-day free trial. No payment is due."),
    ("Day 6", "Decide", "Cancel at least 24 hours before the trial ends and you won't be charged."),
    ("Day 7", "Your plan starts", "Yearly and monthly plans renew automatically until you cancel."),
]

BILLING = [
    ("Payment", "Through your Apple ID on the App Store"),
    ("Renewal", "Yearly and monthly renew automatically"),
    ("Cancel", 'Any time in iPhone Settings, at least 24 hours before renewal. <a href="../faq/">How to cancel</a>'),
    ("Currency", "US dollars. The App Store shows your local price before you pay"),
    ("Refunds", 'Handled by Apple. See our <a href="../refund-policy/">Refund Policy</a>'),
]

PRICING_QS = [
    ("Will I be charged when the trial ends?", "Yes, unless you cancel. Cancel at least 24 hours before the trial ends and you won't be charged."),
    ("Does every plan include everything?", "Yes. Yearly, monthly and lifetime all unlock the whole app."),
    ("Can I get a refund?", 'Apple handles refunds for App Store purchases. Go to <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a> and choose Request a refund.'),
]

CHECK = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5 10.5l3.2 3.2L15 7"/></svg>'


def pricing_body():
    rows = "\n".join(
        f"""          <button type="button" class="pick__row{' is-on' if i == 0 else ''}" role="radio" aria-checked="{'true' if i == 0 else 'false'}" data-note="{note}">
            <span class="pick__dot" aria-hidden="true"></span>
            <span class="pick__name">{name}{f' <span class="pick__tag">{tag}</span>' if tag else ''}<small>{sub}</small></span>
            <span class="pick__price">{price}<small>{per}</small></span>
          </button>"""
        for i, (key, name, price, per, sub, tag, note) in enumerate(PLANS)
    )
    included = "\n".join(f'      <li>{CHECK}<span>{x}</span></li>' for x in INCLUDED)
    trial = "\n".join(
        f'      <li><span class="trial__day">{d}</span><span class="trial__dot" aria-hidden="true"></span><h3>{h}</h3><p>{p}</p></li>'
        for d, h, p in TRIAL
    )
    qs = "\n".join(f'      <div><h3>{q}</h3><p>{a}</p></div>' for q, a in PRICING_QS)
    return f"""  <section class="ch ch--price" aria-labelledby="price-h">
    <div class="ch__panel">
      <div class="ch__copy">
        <p class="ch__num">Pricing</p>
        <h1 class="ch__title" id="price-h">Every part of Loopday, three ways to pay.</h1>
        <p class="ch__text">Free to download, with a 7-day free trial. Every plan unlocks the whole app.</p>
        <div class="pick" id="pick" role="radiogroup" aria-label="Plans">
{rows}
        </div>
        <p class="pick__note" aria-live="polite"><b id="pickNote">{PLANS[0][6]}</b></p>
        <div class="pick__cta">{STORE_BUTTON}<span>Choose your plan in the app.</span></div>
      </div>
      <div class="ch__stage ch__stage--phone">
        <div class="phone phone--ch"><div class="phone__screen"><img src="../assets/screens/plan.webp" alt="Loopday plan: 4 days a week, 45 minutes, at the gym, week 1 of 12" width="603" height="1311"></div></div>
      </div>
    </div>
  </section>

  <section class="trial" aria-labelledby="trial-h">
    <h2 class="sec__title" id="trial-h">How the free week works</h2>
    <ol class="trial__steps" id="trial">
{trial}
    </ol>
  </section>

  <section class="incl" aria-labelledby="incl-h">
    <div>
      <h2 class="sec__title" id="incl-h">Every plan includes everything</h2>
      <p class="ch__text">No tiers and no locked features. The only difference is how you pay.</p>
    </div>
    <ul class="incl__list">
{included}
    </ul>
  </section>

  <section class="bill" aria-labelledby="bill-h">
    <h2 class="sec__title" id="bill-h">Billing, in plain words</h2>
    {specs(BILLING)}
  </section>

  <section class="pq" aria-labelledby="pq-h">
    <h2 class="sec__title" id="pq-h">Questions about paying</h2>
    <div class="pq__grid">
{qs}
    </div>
    <p class="more-link"><a href="../faq/">More answers in the Loopday FAQ</a></p>
  </section>

  <section class="fcta fcta--phone" aria-labelledby="fcta-h">
    <div class="fcta__copy">
      <h2 class="ch__title" id="fcta-h">Start your free week.</h2>
      <p>7 days free, then $59 a year, $19 a month or $199 once.</p>
      {STORE_BUTTON}
    </div>
    <div class="fcta__stage"><div class="phone phone--cta"><div class="phone__screen"><img src="../assets/screens/home.webp" alt="Loopday home screen with today's upper body session" width="603" height="1311" loading="lazy"></div></div></div>
  </section>
{PRICING_JS}"""


PRICING_JS = """<script>
(() => {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  /* plan picker: tap or arrow keys; the billing note follows the selected plan */
  const pick = document.getElementById("pick");
  const note = document.getElementById("pickNote");
  const rows = [...pick.querySelectorAll(".pick__row")];
  const choose = (row, focus) => {
    rows.forEach((r) => { const on = r === row; r.classList.toggle("is-on", on); r.setAttribute("aria-checked", on); r.tabIndex = on ? 0 : -1; });
    note.classList.remove("is-new"); void note.offsetWidth;
    note.textContent = row.dataset.note; note.classList.add("is-new");
    if (focus) row.focus();
  };
  rows.forEach((r, i) => { r.tabIndex = i === 0 ? 0 : -1; r.addEventListener("click", () => choose(r)); });
  pick.addEventListener("keydown", (e) => {
    const i = rows.findIndex((r) => r.classList.contains("is-on"));
    if (e.key === "ArrowDown" || e.key === "ArrowRight") { e.preventDefault(); choose(rows[(i + 1) % rows.length], true); }
    if (e.key === "ArrowUp" || e.key === "ArrowLeft") { e.preventDefault(); choose(rows[(i + rows.length - 1) % rows.length], true); }
  });
  /* free week: the line draws once */
  const trial = document.getElementById("trial");
  if (reduce) trial.classList.add("is-on");
  else { const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { trial.classList.add("is-on"); io.disconnect(); } }), { threshold: 0.5 }); io.observe(trial); }
})();
</script>"""


# ---------------------------------------------------------------- faq

FAQ = [
    ("Using Loopday", [
        ("Is it Loopday or Loop Day?",
         "Loopday, one word. If you searched for the Loop Day workout app, you're in the right place: Loopday is the iPhone app "
         "that plans your week and reshapes today's workout around your time, place and energy."),
        ("What equipment do I need?",
         "Whatever you have. Choose the gym or home in your plan, and change it for any single day in Adjust today."),
        ("Is Loopday good for beginners?",
         "Yes. Your plan is built from your goals, schedule, equipment and experience, and every move has a video."),
        ("How does today's session adapt?",
         "Open Adjust today and set the time you have, where you are and how you feel. Loopday rebuilds the session to match."),
        ("Do I need an Apple Watch?",
         "No. Loopday runs on iPhone with iOS 16.4 or later."),
    ]),
    ("Subscription and billing", [
        ("How much does Loopday cost?",
         f'{PRICE_LINE} <a href="../pricing/">See pricing</a>.'),
        ("How do I cancel my subscription?",
         "Open the Settings app on your iPhone, tap your name, then Subscriptions. Choose Loopday and tap Cancel Subscription. "
         "Cancel at least 24 hours before the current period ends to avoid the next charge. "
         "Deleting the app or your account doesn't cancel your subscription."),
        ("Will I be charged when the free trial ends?",
         "Yes, unless you cancel. Cancel at least 24 hours before the trial ends and you won't be charged."),
        ("How do I get a refund?",
         'Apple handles payments and refunds for App Store purchases. Go to <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>, '
         'choose Request a refund and select your Loopday purchase. Our <a href="../refund-policy/">Refund Policy</a> has the details.'),
    ]),
    ("Apple Health", [
        ("Do I need to connect Apple Health?",
         "No. Connecting Apple Health is optional, and Loopday works without it."),
        ("What does Loopday read from Apple Health?",
         "Only the data types you allow on the iPhone permission screen. Loopday asks first, and only for what the features you turn on need."),
        ("How do I change Apple Health access?",
         "Open the Settings app on your iPhone and go to Health, Data Access &amp; Devices, Loopday. You can turn each data type on or off there."),
        ("Is my health data used for ads?",
         'No. Loopday never uses Apple Health data for advertising and never sells it. See our <a href="../privacy-policy/">Privacy Policy</a>.'),
    ]),
    ("Your data", [
        ("What data does Loopday collect?",
         "Only what it needs to run: your account details, your plan and workouts, basic device information, analytics, "
         'the integrations you connect, and purchase details when you buy. Our <a href="../privacy-policy/">Privacy Policy</a> lists it all.'),
        ("Does Loopday sell my data?",
         "No. We don't sell your personal data."),
        ("How do I delete my account?",
         "In the app, go to Settings, Profile, Delete account. This deletes your account and personal data, except anything we must keep by law. "
         "It doesn't cancel an App Store subscription, so cancel that in your iPhone Settings too."),
        ("How do I contact Loopday?",
         f'Email <a href="mailto:{EMAIL}">{EMAIL}</a>, or see <a href="../support/">Support</a>.'),
    ]),
]


def strip_tags(s):
    import re
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def faq_body():
    # Two columns: the group name stays on the left while its questions scroll on the right.
    groups = []
    for group, qs in FAQ:
        items = "\n".join(f'        <div class="faqg__item"><h3>{q}</h3><p>{a}</p></div>' for q, a in qs)
        groups.append(f"""    <section class="faqg">
      <h2 class="sec__title faqg__title">{group}</h2>
      <div class="faqg__list">
{items}
      </div>
    </section>""")
    return f"""  <div class="faq-groups">
{chr(10).join(groups)}
  </div>
{cta("Still deciding?", "Try Loopday free for 7 days.")}"""


FAQ_SCHEMA = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
        for _, qs in FAQ for q, a in qs
    ],
}


# ---------------------------------------------------------------- about

ABOUT = f"""  <article class="legal__body">
    <h2>Why we built Loopday</h2>
    <p>Training plans tend to fall apart the first week something changes. A meeting runs late, you're travelling, or you're tired, and the plan no longer fits the day.</p>
    <p>Loopday is built for that. Tell it your goal and the days you can train, and it plans the week. When today changes, set the time, place and effort you have, and the session rebuilds to match. Then it guides you through every set.</p>
    <h2>Who we are</h2>
    <p>Loopday is made by Loopday Labs Private Limited, a company registered in India.</p>
    <h2>Loopday at a glance</h2>
    <ul>
      <li><strong>App:</strong> Loopday: Personalized Workouts, on the <a href="{STORE}">App Store</a> since December 2025</li>
      <li><strong>Works on:</strong> iPhone, iOS 16.4 or later</li>
      <li><strong>Company:</strong> Loopday Labs Private Limited</li>
      <li><strong>Also written as:</strong> Loop Day</li>
      <li><strong>Contact:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li><strong>Follow:</strong> <a href="https://www.linkedin.com/company/loopday/">LinkedIn</a>, <a href="https://www.instagram.com/loopdayapp/">Instagram</a>, <a href="https://www.youtube.com/@loopdayapp">YouTube</a></li>
    </ul>
    <p>Writing about Loopday? Our <a href="../press/">press kit</a> has the logo and screenshots.</p>
  </article>
{cta("Your next session is ready.")}"""


# ---------------------------------------------------------------- press

ONE_LINE = ("Loopday is an iPhone app that builds personalized workouts around your schedule "
            "and reshapes today's session to the time, place and effort you have.")

LOGOS = [
    ("icon-rounded-1024.png", "App icon, rounded", "PNG, 1024 × 1024"),
    ("icon-1024.png", "App icon, square", "PNG, 1024 × 1024"),
    ("mark-transparent.png", "Mark, transparent", "PNG, 608 × 607"),
]
SHOTS = [
    ("home", "Today's session"), ("plan", "Weekly plan"), ("adjust", "Adjust today"),
    ("player", "Guided sets"), ("lock", "Lock screen rest timer"), ("progress", "Progress"),
]


def tile(src, href, name, meta, kind):
    return (f'      <a class="press-tile press-tile--{kind}" href="{href}" download>'
            f'<span class="press-tile__img"><img src="{src}" alt="{html.escape(name)}" loading="lazy"></span>'
            f'<strong>{name}</strong><small>{meta}</small></a>')


def press_body():
    logos = "\n".join(tile(f"../assets/press/{f}", f"../assets/press/{f}", n, m, "logo") for f, n, m in LOGOS)
    shots = "\n".join(
        tile(f"../assets/screens/{s}.webp", f"../assets/press/screen-{s}.png", n, "PNG, 603 × 1311", "shot") for s, n in SHOTS
    )
    return f"""  <article class="legal__body">
    <h2>Loopday in one line</h2>
    <p class="press-line">{ONE_LINE}</p>
    <p>Shorter: <strong>Loopday: personalized workouts that fit your schedule.</strong></p>
    <h2>Facts</h2>
    <ul>
      <li><strong>Name:</strong> Loopday, one word with a capital L</li>
      <li><strong>Company:</strong> Loopday Labs Private Limited, India</li>
      <li><strong>Platform:</strong> iPhone, iOS 16.4 or later</li>
      <li><strong>Launched:</strong> December 2025, on the <a href="{STORE}">App Store</a></li>
      <li><strong>Price:</strong> {PRICE_LINE}</li>
      <li><strong>Website:</strong> <a href="{SITE}/">loopdayapp.com</a></li>
      <li><strong>Press contact:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></li>
    </ul>
  </article>
  <section class="press-group">
    <h2 class="h2">Logo</h2>
    <p class="press-note">Please use the logo as it is: no new colors, stretching or effects.</p>
    <div class="press-grid press-grid--logo">
{logos}
    </div>
  </section>
  <section class="press-group">
    <h2 class="h2">Screenshots</h2>
    <div class="press-grid">
{shots}
    </div>
  </section>
  <p class="press-all"><a class="nav__cta" href="../assets/press/loopday-press-kit.zip" download>Download everything (.zip)</a></p>"""


# ---------------------------------------------------------------- pages

PAGES = {
    "features": dict(
        title="Loopday Features | Workouts planned around your week",
        description="See what Loopday does: a plan built around your days, today's session reshaped to your time, place and effort, "
                    "video for every move, a lock screen rest timer and progress for every lift.",
        body=features_body(),
        body_class="page-legal page-features",
        main_class="fpage wrap",
    ),
    "pricing": dict(
        title="Loopday Pricing | 7-day free trial, then $59 a year",
        description="Loopday is free to download with a 7-day free trial. Then $59 a year, $19 a month, or $199 once.",
        body=pricing_body(),
        body_class="page-legal page-features",
        main_class="fpage wrap",
    ),
    "faq": dict(
        title="Loopday FAQ | Cancel, refunds, Apple Health and your data",
        description="Answers about Loopday: how to cancel, refunds, the free trial, Apple Health access, deleting your account and what data Loopday keeps.",
        h1="Loopday FAQ",
        lede="How to cancel, get a refund, manage Apple Health and look after your data.",
        body=faq_body(),
        schema=FAQ_SCHEMA,
    ),
    "about": dict(
        title="About Loopday | Loopday Labs",
        description="Loopday is a personalized workout app for iPhone, made by Loopday Labs Private Limited. Here's why we built it.",
        h1="About Loopday",
        lede="Most plans assume a perfect week. Loopday plans for the one you have.",
        body=ABOUT,
    ),
    "press": dict(
        title="Loopday Press Kit | Logo, screenshots and facts",
        description="Download the Loopday logo and app screenshots, with a one-line description and key facts for press.",
        h1="Loopday press kit",
        lede=f'Logos, screenshots and the facts you need to write about Loopday. For anything else, email <a href="mailto:{EMAIL}">{EMAIL}</a>.',
        body=press_body(),
    ),
}


def main():
    for slug, p in PAGES.items():
        out = ROOT / slug / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(site.page(slug, **p))
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
