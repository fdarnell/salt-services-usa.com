# Page specs for saltservicesusa.com — bodies, titles, descriptions, FAQs.
# Edit copy here, then run: python3 _build/gen.py
from gen import (SPRINKLE, icon, check_li, coraline_section, faq_html, faq_ld,
                 service_ld, BIZ)
from showcase_content import SHOWCASE, SOFTWARE_TEASER, SOFTWARE_BODY, SHOT_CRM, SHOT_CRM_2, sw_feature, shot, phone_shot

PHONE = BIZ["phone_display"]
TEL = BIZ["phone_tel"]

def cta_band(heading, blurb, btn_text="Get your free growth plan", btn_href="/contact/#form"):
    return f"""<section class="section section-navy cta-band">
  <div class="wrap">
    <div>
      <h2>{heading}</h2>
      <p>{blurb}</p>
    </div>
    <div><a class="btn btn-accent" href="{btn_href}">{btn_text}</a></div>
  </div>
</section>
"""

SERVICE_CARDS = f"""<ul class="card-grid">
  <li class="card">{icon('web')}
    <h3>Web design</h3>
    <p>Hand-built sites that load fast, rank on Google, and turn visitors into calls and form fills. Own it outright or rent it monthly.</p>
    <a class="card-link" href="/services/web-design/">Web design &rsaquo;</a>
  </li>
  <li class="card">{icon('seo')}
    <h3>SEO &amp; AEO</h3>
    <p>Three genuinely useful pages a month that win Google searches and get your business cited by AI assistants.</p>
    <a class="card-link" href="/services/seo-aeo/">SEO &amp; AEO &rsaquo;</a>
  </li>
  <li class="card">{icon('ads')}
    <h3>Digital advertising</h3>
    <p>Google and Meta campaigns with every dollar tracked to a real lead. We'll tell you plainly if your budget won't work.</p>
    <a class="card-link" href="/services/digital-advertising/">Digital advertising &rsaquo;</a>
  </li>
  <li class="card">{icon('crm')}
    <h3>CRM implementation</h3>
    <p>Every lead tracked, followed up, and closed. Pipelines, automations, missed-call text-back, and training for your team.</p>
    <a class="card-link" href="/services/crm-implementation/">CRM implementation &rsaquo;</a>
  </li>
  <li class="card">{icon('ai')}
    <h3>AI implementation</h3>
    <p>AI that answers leads in seconds, drafts follow-ups, and books appointments — wired into your CRM with a human in the loop.</p>
    <a class="card-link" href="/services/ai-implementation/">AI implementation &rsaquo;</a>
  </li>
  <li class="card">{icon('app')}
    <h3>Custom apps</h3>
    <p>Software built around how your business actually works: estimating, scheduling, booking, whatever you still do by hand. From $10,000.</p>
    <a class="card-link" href="/services/custom-app-development/">Custom apps &rsaquo;</a>
  </li>
</ul>"""

# ============================================================ HOME
HOME_FAQS = [
    ("What does Salt Services actually do?",
     "We're a marketing and AI implementation agency. We build websites that rank on Google, run Google and Meta ad campaigns, set up CRMs so every lead gets tracked and followed up, and wire in AI to respond to leads faster than a human can. Most clients start with one service and add the rest as the leads pick up."),
    ("Do you only work with businesses near Kodak?",
     "East Tennessee is home turf — Kodak, Sevierville, Pigeon Forge, Gatlinburg, Knoxville, Maryville, Dandridge — and we like meeting clients face to face. Websites, SEO, and ad management travel well though, so we take on clients outside the area too."),
    ("How much does marketing with Salt Services cost?",
     "It depends on what you need, so we won't print a made-up number here. After the inquiry form and a short call, you get a written quote with a flat price and exactly what it covers. If we think you don't need something, we'll say so."),
    ("Why is the company called Salt Services?",
     "The name comes from Matthew 5:13 — \"you are the salt of the earth.\" We started this agency to help small businesses salt up their web presence and their cash flow. The story is on our about page."),
]

HOME_BODY = f"""<section class="hero hero-3d">
  <div id="hero-scene" aria-hidden="true"></div>
  <span class="hero-hud b1" aria-hidden="true">Now forming: <span id="shape">HAND</span> &middot; cursor repels</span>
  <span class="hero-hud b2" aria-hidden="true">N = 14,000</span>
  <div class="wrap">
    <h1 class="hero-kicker reveal" style="animation-delay:.2s">Marketing &amp; web design agency &middot; Kodak &amp; Sevierville, TN</h1>
    <p class="hero-title reveal" style="animation-delay:.4s">Get found.<br>Get <span class="accent">answered</span>.<br>Get more leads.</p><!-- accent word renders italic serif amber -->
    <p class="lead reveal" style="animation-delay:.6s">Salt Services is a marketing and AI implementation agency in Kodak, Tennessee. We build websites that rank on Google and get cited by AI, run ads that pay for themselves, and set up CRMs and AI so no lead ever slips through the cracks.</p>
    <p class="reveal" style="animation-delay:.8s">
      <a class="btn btn-accent" href="/contact/#form">Get your free growth plan</a>
      <a class="btn btn-ghost" href="tel:{TEL}">Call {PHONE}</a>
    </p>
    <p class="hero-note reveal" style="animation-delay:1s">The plan is a real audit — we review your website, your Google profile, and your top competitor, then tell you exactly what we'd fix. Free, and yours to keep either way.</p>
  </div>
</section>
<script type="importmap">
{{ "imports": {{ "three": "/js/vendor/three.module.js" }} }}
</script>
<script type="module" src="/js/hero3d.js"></script>
{SHOWCASE}

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>Five services, one lead pipeline</h2>
      {SPRINKLE}
      <p>Everything we build feeds the same goal: more of the right people finding you, calling you, and becoming customers.</p>
    </div>
    {SERVICE_CARDS}
  </div>
</section>

<section class="section section-alt">
  <div class="wrap prose">
    <h2>Where do your customers actually look for you now?</h2>
    {SPRINKLE}
    <p>Two places. Google, same as the last twenty years — and AI assistants, which is newer than most marketing playbooks. When somebody in Sevier County needs a plumber, a cabin cleaner, or a dentist, they either search and call whoever ranks, or they ask ChatGPT and call whoever it names. Either way, most of the decision happens before the phone ever rings.</p>
    <p>That's the whole reason our services look the way they do. The <a href="/services/web-design/">website</a> and the monthly <a href="/services/seo-aeo/">SEO and AEO pages</a> win the searches and the AI citations. <a href="/services/digital-advertising/">Ads</a> buy the top spot while the free rankings compound. And the <a href="/services/crm-implementation/">CRM</a> and <a href="/services/ai-implementation/">AI follow-up</a> make sure a lead that took months to earn doesn't die in a voicemail box.</p>
  </div>
</section>

<section class="section section-navy">
  <div class="wrap">
    <div class="section-head">
      <h2>Why hire the young agency?</h2>
      {SPRINKLE}
      <p>We're new enough to care about every single client and old enough to know what we're doing. Here's what that gets you.</p>
    </div>
    <ul class="card-grid card-grid two">
      <li class="card">
        <h3>Hungry, and reachable</h3>
        <p>We're a young company with something to prove. Your calls get answered, your work gets shipped, and your account never gets handed down to whoever's newest.</p>
      </li>
      <li class="card">
        <h3>One system, not five vendors</h3>
        <p>Your website, ads, CRM, and AI are built by one team to work as one pipeline. Leads stop falling through the gaps between vendors, because there are no gaps.</p>
      </li>
      <li class="card">
        <h3>Local enough to shake hands</h3>
        <p>We're in Kodak — fifteen minutes from Sevierville, about twenty-five from Knoxville. If you'd rather talk across a table than a screen, we'll come to you.</p>
      </li>
      <li class="card">
        <h3>Reports you can actually read</h3>
        <p>Every month you'll know what got done, what it cost, and what it produced — in plain English, not a 40-page PDF of charts nobody opens.</p>
      </li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>Recent work</h2>
      {SPRINKLE}
      <p>We're a young agency, so instead of telling you our work is good, here it is — live sites you can click on right now. These are the local ones; we build for clients well beyond Sevier County too.</p>
    </div>
    <ul class="card-grid">
      <li class="card work-card">
        <a href="https://www.mtnlandscapers.com/" target="_blank" rel="noopener">
          <img src="/images/work/mountain-landscapers.webp" alt="Mountain Landscapers website — a crew member finishing fresh concrete behind the headline 'Landscape Design and Installation, Sevierville, TN'" width="640" height="400" loading="lazy">
          <div class="work-body">
            <h3>Mountain Landscapers</h3>
            <p>Landscape design and hardscapes, built page by page to win Sevier County searches.</p>
            <span class="card-link">Visit the live site &rsaquo;</span>
          </div>
        </a>
      </li>
      <li class="card work-card">
        <a href="https://www.downtown-riverrentals.com/" target="_blank" rel="noopener">
          <img src="/images/work/downtown-river-rentals.webp" alt="Downtown River Rentals website — cottage porch photo behind 'Riverside Vacation Homes in Pigeon Forge' with Check availability and See the cottages buttons" width="640" height="400" loading="lazy">
          <div class="work-body">
            <h3>Downtown River Rentals</h3>
            <p>A direct-booking site for Pigeon Forge vacation cottages — bookings without the platform commission.</p>
            <span class="card-link">Visit the live site &rsaquo;</span>
          </div>
        </a>
      </li>
      <li class="card work-card">
        <a href="https://www.blessedbeginningstire.com/" target="_blank" rel="noopener">
          <img src="/images/work/blessed-beginnings.webp" alt="Blessed Beginnings Tire &amp; Service website: the shop's roll-up door and a tire beside the headline 'Every car gets treated like it's our own'" width="640" height="400" loading="lazy">
          <div class="work-body">
            <h3>Blessed Beginnings Tire &amp; Service</h3>
            <p>A family-run tire shop site with a penny tread check, a sidewall size reader and two-step booking.</p>
            <span class="card-link">Visit the live site &rsaquo;</span>
          </div>
        </a>
      </li>
    </ul>
    <p class="work-more"><a class="btn btn-navy" href="/work/">See all our work</a></p>
  </div>
</section>

{SOFTWARE_TEASER}
<section class="section section-alt">
  <div class="wrap">
    <div class="section-head">
      <h2>How working with us starts</h2>
      {SPRINKLE}
    </div>
    <ul class="card-grid">
      <li class="card">
        <span class="step-num" aria-hidden="true">01</span>
        <h3>Tell us about your business</h3>
        <p>Fill out the inquiry form — it takes about two minutes and asks just enough for us to do real homework before we call.</p>
      </li>
      <li class="card">
        <span class="step-num" aria-hidden="true">02</span>
        <h3>Get a real plan, free</h3>
        <p>We look at your market, your competition, and your current web presence, then walk you through what we'd do and what it costs. Keep the plan either way.</p>
      </li>
      <li class="card">
        <span class="step-num" aria-hidden="true">03</span>
        <h3>Watch the pipeline fill</h3>
        <p>We build, you approve, and every lead lands in your CRM where you can see it. No guessing whether the marketing is working.</p>
      </li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>Who we're built for</h2>
      {SPRINKLE}
      <p>The pipeline is the same everywhere — website, visibility, follow-up. What changes is the local knowledge, and East Tennessee is the part we know cold.</p>
    </div>
    <ul class="card-grid">
      <li class="card">
        <h3>Tourism &amp; hospitality</h3>
        <p>Cabin companies, attractions, and restaurants on the corridors from Sevierville to Gatlinburg. Seasonal ad budgets, direct bookings, and pages that win trip-planning searches.</p>
      </li>
      <li class="card">
        <h3>Home-service trades</h3>
        <p>HVAC, plumbing, roofing, landscaping. Local search is the whole game here, and missed-call text-back rescues the jobs that used to go to whoever answered second.</p>
      </li>
      <li class="card">
        <h3>Health &amp; wellness</h3>
        <p>Dentists, chiropractors, therapists, med spas. Booking-first websites, review momentum, and follow-up that fills the calendar without burdening the front desk.</p>
      </li>
      <li class="card">
        <h3>Professional services</h3>
        <p>Law, accounting, insurance, real estate. Trust-first sites and neighborhood-level SEO, because nobody hires a professional from a thin, slow web page.</p>
      </li>
      <li class="card">
        <h3>Retail &amp; local shops</h3>
        <p>From Parkway storefronts to Knoxville boutiques. Google Maps presence, social advertising, and a site that answers the question every visitor has: is it worth the drive?</p>
      </li>
      <li class="card">
        <h3>Not on the list?</h3>
        <p>If your customers search for what you do — and they do — the same pipeline applies. <a href="/contact/">Tell us what you run</a> and we'll tell you honestly whether we can help.</p>
      </li>
    </ul>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="section-head">
      <h2>Where we work</h2>
      {SPRINKLE}
      <p>Based in Kodak, serving businesses across East Tennessee: <a href="/service-areas/sevierville/">Sevierville</a>, <a href="/service-areas/knoxville/">Knoxville</a>, <a href="/service-areas/pigeon-forge/">Pigeon Forge</a>, <a href="/service-areas/gatlinburg/">Gatlinburg</a>, <a href="/service-areas/maryville/">Maryville</a>, <a href="/service-areas/dandridge/">Dandridge</a>, and beyond. Websites and SEO clients come from anywhere. See all <a href="/service-areas/">service areas</a>.</p>
      <p>Kodak puts us fifteen minutes from Sevierville's Parkway, about twenty-five from downtown Knoxville, and roughly the same from <a href="/service-areas/dandridge/">Dandridge's courthouse square</a> — close enough to meet every client face to face, and far enough into the county to know what a small-town budget actually looks like.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap prose">
    <h2>Promises we'll put in writing</h2>
    {SPRINKLE}
    <p>A young agency doesn't get to lean on a twenty-year track record, so we lean on terms instead:</p>
    <ul class="checklist">
      {check_li("A flat, written quote before any work starts — no hourly meter, no surprise line items")}
      {check_li("You own your ad accounts and your data, and on the buyout option, your website outright")}
      {check_li("Every new page ships on a private preview link you approve before it goes live")}
      {check_li("A monthly report in plain English: what got done, what it cost, what it produced")}
      {check_li("If we think you shouldn't buy something, we say so — including our own services")}
    </ul>
  </div>
</section>
""" + faq_html(HOME_FAQS) + cta_band(
    "Ready for step one?",
    "The inquiry form takes about two minutes, and it gets you a real growth plan — free, whether or not you hire us.",
    "Fill out the inquiry form", "/contact/#form")

# ============================================================ SERVICES HUB
SERVICES_HUB_BODY = f"""<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h1>Marketing services built to work as <em>one system</em></h1>
      {SPRINKLE}
      <p>Most agencies sell you a website <em>or</em> ads <em>or</em> SEO and leave you to glue it together. We build the whole pipeline: a site that ranks, ads that fill it with visitors, a CRM that catches every lead, and AI that responds before your competitors wake up.</p>
    </div>
    {SERVICE_CARDS}
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="prose">
      <h2>How the pieces fit together</h2>
      {SPRINKLE}
      <p>Think of it as a water system. Your <a href="/services/web-design/">website</a> is the well — everything else is worthless if it's dry. <a href="/services/seo-aeo/">SEO and AEO</a> keep it filling steadily and for free, month after month. <a href="/services/digital-advertising/">Advertising</a> is the pump you turn on when you want more volume right now. Your <a href="/services/crm-implementation/">CRM</a> is the tank that catches every drop, and <a href="/services/ai-implementation/">AI</a> makes sure none of it evaporates while you're busy running the business. When the job itself is the bottleneck, a <a href="/services/custom-app-development/">custom app</a> takes the hand work out of it.</p>
      <p>You don't have to buy the whole system on day one. Most clients start where the leak is worst — usually the website or the follow-up — and add from there. On the first call we'll tell you which piece we'd fix first and why.</p>
    </div>
  </div>
</section>
""" + cta_band("Not sure which service you need?",
               f"That's what the free growth plan is for. Tell us about your business and we'll point at the leak. Or call {PHONE}.")

# ============================================================ CRM
CRM_FAQS = [
    ("How much does CRM implementation cost?",
     "Setup starts at $1,000. Where it lands above that depends on how many pipelines, automations and connections your business needs, so we quote it flat and in writing after a short call. You'll know the setup price and the monthly price before we start. No hourly meter running."),
    ("We're a two-person shop. Do we really need a CRM?",
     "If you've ever forgotten to call a lead back, yes. Small teams feel the benefit fastest, because one missed follow-up is a bigger share of the month. A basic setup, leads in and reminders out, is cheap insurance."),
    ("Can the CRM text customers for us?",
     "Yes. Texting is usually the highest-impact automation we set up. Missed-call text-back alone rescues callers who would otherwise just try the next business on the list. Review requests and appointment reminders go out the same way."),
    ("What happens to the contacts in our spreadsheet or old system?",
     "We move them. Every setup includes importing your existing contacts and job history, so you start with your whole book of business in one place instead of an empty database."),
    ("Can the CRM connect to our estimating or job software?",
     "Often, yes. For a Sevier County landscaping company we built the estimating app to talk to the CRM directly, so a booked visit or a signed estimate moves the deal forward without anyone dragging a card. If you already use a tool you like, we check what it can connect to before we promise anything."),
    ("Do you set up CRMs outside East Tennessee?",
     "Yes. We're in Kodak, so owners in Sevier, Knox, Blount and Jefferson counties usually get their training in person. For the rest of Tennessee we do the setup remotely and train your team over a screen share, and the CRM works the same either way."),
]

CRM_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1>CRM implementation for <em>Tennessee</em> small businesses</h1>
    {SPRINKLE}
    <p>Right now your leads probably live in five places: missed calls, text threads, a Facebook inbox, somebody's email, and a legal pad by the register. Every one of those is a spot where a paying customer can quietly disappear. A CRM puts every lead in one pipeline where nothing gets forgotten. We do the part nobody has time for, which is setting it up so your team actually uses it.</p>

    <h2>What does CRM implementation include?</h2>
    <p>Everything between "we should get organized" and your team using it every day without thinking about it:</p>
    <ul class="checklist">
      {check_li("Pipeline design that matches how your business actually sells")}
      {check_li("Lead capture wired in from your website, Google Business Profile, and social pages")}
      {check_li("Missed-call text-back, so a call you can't take still becomes a conversation")}
      {check_li("Calls and texts from the CRM on your business number, on a laptop or a phone")}
      {check_li("Automated follow-up by text and email, plus reminders that keep coming back until someone calls")}
      {check_li("Review requests that go out after a job wraps, with a polite follow-up if they forget")}
      {check_li("Contact migration from spreadsheets or your old system")}
      {check_li("Training for your team, in person if you're in East Tennessee")}
    </ul>

    <h2>What a real CRM setup looks like</h2>
    <p>Here's one we run every day. A landscaping company in Sevier County was losing jobs in the gap between "can you come look at my yard?" and a signed estimate. Leads came in by phone, website and Facebook, and whoever answered kept the details in their head.</p>
    <p>Now every lead lands in one inbox. A missed call gets a text back within seconds. When the estimate visit is booked, the deal moves to the next stage on its own. The crew draws the yard on a tablet in our <a href="/software/">estimating app</a>, the price book does the math, and the customer signs on their phone. That signature moves the deal again, and nobody has to remember to update anything. When the job is finished, one tap sends a review request. Up to two reminders follow a few days apart, and they stop as soon as the customer opens the link.</p>
    <p>The owner can see every open lead, every estimate waiting on a signature and every job on the calendar from one login. That's the bar we set for every CRM we build.</p>

    <h2>Which CRM do you set up?</h2>
    <p>For most clients it's <a href="/coraline/">Coraline</a>, the CRM we wrote ourselves and run Salt Services on. We answer our own leads in it, and we fix it ourselves when something needs changing, so you're never stuck waiting on a help desk in another time zone. You can see the screens on our <a href="/software/#crm">software page</a>, or <a href="https://my.saltservicesusa.com/start/?plan=growth">try Coraline free for 14 days</a>.</p>
    <p>Already on something else? If it's working, we'll build around it. If it's the reason you're reading this page, we'll move you off it carefully.</p>

    <h2>How long does implementation take?</h2>
    <p>A simple setup can go live in as little as three days. Bigger ones, with several pipelines or connections to other software, take longer, but never months. We go in this order, so the system starts paying for itself while the rest is still being built:</p>
    <ul class="checklist">
      {check_li("A short call to map how leads reach you today and where they slip through")}
      {check_li("Lead capture and missed-call text-back first, because that's where the money leaks")}
      {check_li("Your contacts moved over, then the pipeline stages and follow-up")}
      {check_li("Review requests and any connections to your estimating or job software")}
      {check_li("Training for whoever answers the phone, and a check-in after the first few weeks")}
    </ul>

    <h2>What does CRM setup cost?</h2>
    <p>CRM setup starts at $1,000. You get two numbers in writing before we start: a flat price for the setup and a monthly price for the CRM. What moves the setup price above that is mostly how many pipelines you need, how many contacts we're moving, and whether we're connecting other software. A two-person shop that wants leads in one place and missed-call text-back is a much smaller job than a company with sales, scheduling and crews all in one system. If a smaller setup will do the job, we'll tell you.</p>

    <h2>CRM setup in Knoxville, Sevierville and across Tennessee</h2>
    <p>We're based in Kodak, between Knoxville and Sevierville, and most of our clients are close enough that we can sit down at their counter and set it up with them. Contractors, landscapers, fence companies, cabin rentals and shops along the Parkway all lose leads the same way: the phone rings while everyone's busy. Outside East Tennessee we set up remotely and train over a screen share. Wherever you are in the state, you get the same CRM and the same people answering when you call <a href="tel:{BIZ['phone_tel']}">{BIZ['phone_display']}</a>.</p>

    <h2>Where a CRM fits in the bigger picture</h2>
    <p>A CRM catches leads; it doesn't create them. That's what your <a href="/services/web-design/">website</a>, <a href="/services/seo-aeo/">SEO</a>, and <a href="/services/digital-advertising/">ad campaigns</a> are for. Once the pipeline is full, <a href="/services/ai-implementation/">AI</a> can work it faster than any person, answering new leads in seconds and drafting follow-ups your team just approves. We build all of it, which is why the pieces fit.</p>
  </div>
</section>
""" + faq_html(CRM_FAQS, "CRM questions, answered straight") + cta_band(
    "Stop losing leads you already paid for",
    "Tell us how leads reach you today and we'll show you where they're leaking, before you spend a dollar on new marketing.")

# ============================================================ CUSTOM APPS
APPS_FAQS = [
    ("How much does a custom app cost?",
     "Custom apps start at $10,000. Where a build lands above that depends on how many screens it has, how many kinds of people log in, and what it has to connect to. We quote it flat and in writing after we've seen how you work, so you know the number before we write any code."),
    ("Why does a custom app cost more than a website?",
     "A website mostly shows information. An app does work: it does the math, stores your customers' records, sends texts, takes signatures and payments, and has to be right every time someone taps a button. That's more to build and a lot more to test."),
    ("Can you just add a feature to software we already use?",
     "Sometimes, if the software lets outside tools connect to it. We check what it allows before we promise anything. If a small tool on your website would solve the problem, we'll tell you that instead of selling you a whole app."),
    ("Will it work on phones and tablets?",
     "Yes. Everything we build works in the browser on a computer, an iPhone, an iPad or an Android phone. The estimating app on this page is used on a tablet in customers' driveways. Ask us about an App Store version if you need one; our own calendar app is headed there now."),
    ("Who fixes it when something needs changing?",
     "We do. The people who wrote it are the people who answer the phone, so a change doesn't start with a support ticket. Every quote spells out what's included after launch."),
    ("Do you build apps for businesses outside East Tennessee?",
     "Yes. Most of the work happens on a screen share anyway. Owners in Sevier, Knox, Blount and Jefferson counties usually get an in-person sit-down to map out the job, and everyone else gets the same thing over video."),
]

APPS_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1>Custom app development, <em>from $10,000</em></h1>
    {SPRINKLE}
    <p>Most small businesses run on five subscriptions and a lot of copying things by hand. When none of the off-the-shelf tools fit the way your business actually works, we write one that does. Custom apps start at $10,000, quoted flat and in writing before we start.</p>
    <p><a class="btn btn-accent" href="/contact/#form">Tell us what you need built</a></p>

    <h2>What does a custom app cost?</h2>
    <p>Custom apps start at $10,000. That's the floor for a working app with logins, saved records and the screens your team uses every day. What moves the price above that:</p>
    <ul class="checklist">
      {check_li("How many screens and steps the job has")}
      {check_li("How many kinds of people log in: owner, office, crew, customers")}
      {check_li("Connections to other software, like a CRM, a payment processor or texting")}
      {check_li("Moving your existing records in from spreadsheets or an old system")}
      {check_li("An App Store version, if you need one on top of the browser version")}
    </ul>
    <p>You get the build price in writing, along with anything that runs monthly after launch, before we write a line of code. If a smaller tool on your website would fix the problem for a lot less, we'll say so.</p>

    <h2>Apps we've built</h2>
    <p>Everything on our <a href="/software/">software page</a> is ours, written line by line and in use right now:</p>
    <ul class="checklist">
      {check_li('<strong>An estimating app</strong> built for a Sevier County landscaping company and now running a fence company too. The crew sketches the yard on a tablet, the price book does the math, and the customer signs and pays the deposit on their phone. <a href="/software/#estimating">See the screens</a>.')}
      {check_li('<strong><a href="/coraline/">Coraline</a></strong>, the CRM we run Salt Services on. Calls, texts, email and website leads in one inbox, with a pipeline, reminders and review requests.')}
      {check_li('<strong>A client portal</strong> where every Salt Services client logs in to see their leads, their Google numbers and their invoices.')}
      {check_li('<strong>A household calendar</strong> with a shared grocery list and mileage log, built for our own family and headed to the App Store.')}
    </ul>
    <p>Smaller tools live on client websites: <a href="https://www.mtnlandscapers.com/rent/" target="_blank" rel="noopener">equipment rental booking</a> with text reminders, a penny tread check for a tire shop, and a 3D wheel you can try powder-coat colors on.</p>

    <h2>What kind of app makes sense?</h2>
    <p>The best ones start with a job somebody does by hand every week. Writing up estimates at the kitchen table at night. Re-typing the same customer into three systems. Booking rentals over the phone. Chasing signatures by email. If you can describe the steps, we can usually build them, and the app pays for itself in hours your team gets back.</p>
    <p>It doesn't have to be a big job. It has to be a job that comes up every week.</p>

    <h2>How a custom app build works</h2>
    <ul class="checklist">
      {check_li("We sit down with whoever does the work today and watch how it's done, paper and all")}
      {check_li("You get a written quote: what the app does, what it costs, and when you'll see it")}
      {check_li("We build the part that saves the most time first, so your team is using it early")}
      {check_li("Your team tries it on real jobs and tells us what's wrong, and we fix it")}
      {check_li("Launch, training, and a check-in after the first few weeks")}
    </ul>

    <h2>Built in Kodak, Tennessee</h2>
    <p>We're between Knoxville and Sevierville, and we write the software ourselves. No overseas hand-off. When something needs changing, you call <a href="tel:{TEL}">{PHONE}</a> and talk to the people who wrote it. Apps work best alongside the rest of what we do: a <a href="/services/web-design/">website</a> that brings in the leads, a <a href="/services/crm-implementation/">CRM</a> that catches them, and an app that handles the job once it's sold.</p>
  </div>
</section>
""" + faq_html(APPS_FAQS, "Custom app questions, answered straight") + cta_band(
    "Got a job you still do by hand?",
    f"Tell us what eats your week and we'll tell you honestly whether an app can fix it. Custom apps start at $10,000. Or call {PHONE}.",
    "Tell us what you need built")

# ============================================================ AI
AI_FAQS = [
    ("Will AI make my business sound robotic?",
     "Not if it's set up right. We train it on your services, your service area, and your tone — and we cap what it's allowed to say. The goal is answers that sound like your best employee on their best day, and a handoff to a human the moment a conversation needs one."),
    ("Is AI going to replace my staff?",
     "No — it covers the hours and gaps your staff can't. Nights, weekends, the middle of a job when nobody can grab the phone. Your people still close the deals; the AI just makes sure there's a warm lead waiting instead of a cold voicemail."),
    ("What if the AI gives a customer a wrong answer?",
     "We build guardrails for exactly this. The AI only answers from information you've approved, and anything outside its lane — pricing edge cases, complaints, emergencies — gets routed to a person immediately. You review transcripts, and its answers tighten up over time."),
    ("Do we need to buy new software for this?",
     "Usually not. Most of what we implement runs inside the CRM, which you likely need anyway. If you're already on Coraline, our CRM, AI is an upgrade to what you have, not another subscription to babysit."),
]

AI_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1><em>AI</em> implementation for Tennessee small businesses</h1>
    {SPRINKLE}
    <p>Forget the hype for a minute. For a local business, AI is useful for one plain reason: it answers in seconds, at 2 a.m., on a Sunday, while you're on a ladder. Speed wins leads — the first business to respond usually gets the job — and AI is how a small team responds first every single time.</p>

    <h2>What can AI actually do for a local business?</h2>
    <p>Here's what we implement most, in rough order of payoff:</p>
    <ul class="checklist">
      {check_li("Answer missed calls by text, qualify the lead, and book the appointment")}
      {check_li("Reply to website chats and Facebook messages instantly, any hour")}
      {check_li("Draft follow-up texts and emails your team approves with one tap")}
      {check_li("Answer the questions you get forty times a week — hours, pricing ranges, service area")}
      {check_li("Write first-draft responses to Google reviews, good and bad")}
      {check_li("Summarize calls and conversations so nothing gets lost between shifts")}
    </ul>

    <h2>How do you implement AI without breaking what already works?</h2>
    <p>Carefully, and one piece at a time. We start with an audit of how leads and questions flow through your business today. Then we pick the one or two spots where speed is costing you money — almost always missed calls and after-hours messages — and wire AI into just those. Every assistant gets guardrails: approved answers only, human handoff on anything sensitive, and transcripts you can read. Once the first piece is earning, we add the next.</p>

    <h2>What does AI implementation cost?</h2>
    <p>Less than a part-time receptionist, which is the honest comparison. The exact number depends on how many channels and automations you want, so we quote it flat after a short call — and if your lead volume is too low for AI to matter yet, we'll tell you to spend the money on <a href="/services/digital-advertising/">ads</a> or <a href="/services/seo-aeo/">SEO</a> first.</p>

    <h2>AI works best on top of a CRM</h2>
    <p>AI needs somewhere to put the leads it catches and a record of every conversation it has. That's a <a href="/services/crm-implementation/">CRM</a> — and if you don't have one yet, we implement both together so the whole thing works on day one. It's the same pipeline your <a href="/services/web-design/">website</a> feeds.</p>
  </div>
</section>
""" + faq_html(AI_FAQS, "The AI questions every owner asks") + cta_band(
    "Find out what AI could handle for you",
    "Tell us where your team loses the most time — we'll tell you honestly whether AI can take it, and what that would cost.")

# ============================================================ ADS
ADS_FAQS = [
    ("How fast do paid ads produce leads?",
     "Days to weeks, not months — that's the point of paying for placement. Google search ads can produce calls the first week. Meta campaigns usually need two to three weeks of data before they settle in. Either way, you'll see real numbers in the first month, not promises."),
    ("Who owns the ad accounts and the data?",
     "You do. We build campaigns in accounts registered to your business, so if we ever part ways, your history, your audiences, and your results stay yours. Agencies that keep clients hostage through account ownership give this industry a bad name."),
    ("What do you charge to manage ads?",
     "A flat management fee, quoted in writing before we start. Your ad budget goes to Google and Meta, not to us — we don't skim a percentage, so we have no reason to push you to overspend."),
    ("Can you fix a campaign another agency set up?",
     "Usually, yes. We start with an audit of your existing account — often the waste is obvious within an hour: broad keywords, no negative list, conversions counted twice. You get the findings straight, even if the finding is that things look fine."),
]

ADS_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1>Google &amp; Meta ads management in <em>Sevierville</em> &amp; East Tennessee</h1>
    {SPRINKLE}
    <p>Paid ads are the fastest way to put your business in front of people who are ready to buy — and the fastest way to burn money if nobody's watching the account. We run Google and Meta campaigns for East Tennessee businesses with one rule: every dollar gets tracked all the way to a lead in your CRM, so "is it working?" always has a real answer.</p>

    <h2>Should you run Google Ads or Facebook ads?</h2>
    <p>Google catches people who are searching for you right now — "plumber near me", "cabin cleaning sevierville". Meta (Facebook and Instagram) puts you in front of people who weren't searching but fit your customer exactly. If the phone needs to ring this month, we usually start with Google search and add Meta retargeting so visitors who didn't call keep seeing you. If you sell something people discover rather than search for, Meta leads. On the first call we'll tell you which fits your business — it's not the same answer for everyone.</p>

    <h2>What's included in ad management?</h2>
    <ul class="checklist">
      {check_li("Keyword and audience research for your actual service area, not the whole state")}
      {check_li("Ad copy and creative written for your business, not from a template")}
      {check_li("Landing pages built to convert the click into a call or form fill")}
      {check_li("Conversion and call tracking, wired into your CRM")}
      {check_li("Negative keywords and geo-fencing so you stop paying for junk clicks")}
      {check_li("A monthly plain-English report: spend, leads, cost per lead, next moves")}
    </ul>

    <h2>How much should a local business spend on ads?</h2>
    <p>Enough to get real data, and not a dollar more until the data says so. The honest minimum varies by industry — a click costs a lot more for a Knoxville roofer than a Dandridge boutique — so we'd rather give you a real number on the call than print a fake one here. And if your budget genuinely can't buy enough clicks to matter, we'll say so and point you at <a href="/services/seo-aeo/">SEO</a> instead. Ads only work as hard as the page they land on and the follow-up behind it — which is why we also build <a href="/services/web-design/">landing pages</a> and <a href="/services/crm-implementation/">CRM pipelines</a>, and why <a href="/services/ai-implementation/">AI</a> answering your leads in seconds makes the same ad budget close more jobs.</p>
  </div>
</section>
""" + faq_html(ADS_FAQS, "Straight answers about paid ads") + cta_band(
    "Get an honest read on your ad budget",
    "Tell us your market and your monthly number. We'll tell you what it can realistically buy — even if the answer is \"don't run ads yet.\"")

# ============================================================ WEB DESIGN
WEB_FAQS = [
    ("How long does it take to build a website?",
     "Most of our local business sites go live in two to four weeks. The usual bottleneck isn't the build — it's collecting your photos, licenses, and service details. Come with those ready and the fast end of that range is realistic."),
    ("Do I own the website?",
     "On the build-and-own option, completely — the code, the content, and the domain are yours. On the monthly plan, we own the build and you're renting it, which is exactly why the monthly plan costs less up front. We'll lay out both prices and you pick."),
    ("Will my website work on phones?",
     "Yes, and it's not optional — most local searches happen on a phone, often in a parking lot. Every site we build is designed for the phone first, with a tap-to-call button that follows the visitor down the page."),
    ("I already have a website. Can you rebuild it without losing my Google rankings?",
     "Yes. We map every page and search term your current site earns before touching anything, keep or redirect every URL, and move the site only when the new one is verified. Done right, rankings recover fast and then climb — the new site is faster and better structured than what it replaced."),
]

WEB_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1>Web design for <em>Sevierville</em> &amp; Pigeon Forge businesses</h1>
    {SPRINKLE}
    <p>Your website has two jobs: get found, and get the phone to ring. Pretty matters — you should be proud to put the URL on your truck — but pretty is third on the list. We hand-build fast, lean sites structured so Google can rank them, AI assistants can cite them, and a visitor on a phone in a parking lot can call you in two taps.</p>

    <h2>What makes a website actually produce leads?</h2>
    <p>Structure, mostly. A site that produces leads has a dedicated page for every service you offer and every town you serve, because Google ranks pages, not businesses. It loads in about a second, because slow sites lose phone visitors before the headline appears. It answers real questions in plain text, because that's what AI search engines quote. And every page funnels to one action: call, or fill out the form.</p>
    <ul class="checklist">
      {check_li("A page per service and per town — each one built to win its own search")}
      {check_li("Hand-written code, no page-builder bloat: sites that load in about a second")}
      {check_li("Copy written for your business, in your voice, by a human standard")}
      {check_li("Schema markup and question-structured content for Google and AI search")}
      {check_li("Forms wired straight into your CRM, tap-to-call everywhere")}
      {check_li("Hosting setup, analytics, and a preview link for every future change")}
    </ul>

    <h2>How much does a website cost?</h2>
    <p>We offer it two ways. <strong>Build and own:</strong> one project price, and the site, code, and content are yours outright. <strong>Monthly plan:</strong> a lower monthly rate that covers the build, hosting, and ongoing edits — the site is ours, the leads are yours, and you can walk away without a big sunk cost. Which one makes sense depends on your cash flow and how long you plan to keep the business; we'll price both in the quote and you choose.</p>

    <h2>A website is the foundation, not the finish line</h2>
    <p>A great site with no visitors is a billboard in the woods. Once the foundation is up, <a href="/services/seo-aeo/">monthly SEO and AEO</a> grows the searches it can win, <a href="/services/digital-advertising/">Google and Meta ads</a> buy traffic while the SEO compounds, and a <a href="/services/crm-implementation/">CRM</a> makes sure every lead the site produces gets an answer — instantly, if you add <a href="/services/ai-implementation/">AI</a>.</p>
  </div>
</section>
""" + faq_html(WEB_FAQS, "Website questions owners ask us") + cta_band(
    "Get a website quote without a sales pitch",
    "Tell us about your business and your current site, if you have one. We'll come back with both prices — build-and-own and monthly — in writing.")

# ============================================================ SEO / AEO
SEO_FAQS = [
    ("Is SEO still worth it now that people ask AI instead of Google?",
     "Yes — the work just got a second audience. AI assistants recommend businesses by reading the same web pages Google ranks; they cite sites that answer questions clearly and specifically. One well-built page now wins in both places. That's the whole idea behind AEO."),
    ("Do you guarantee first-page rankings?",
     "No, and you should hang up on anyone who does. Nobody controls Google. What we guarantee is the work: pages built and published on schedule, each one targeting a real search, with reporting that shows exactly what's moving. That's what compounds into rankings."),
    ("Why only three pages a month? Can't you build fifty?",
     "We could, and Google would ignore all fifty. Search engines penalize thin, templated pages — fifty near-duplicates hurt the whole site. Three genuinely useful pages a month, each one different enough to deserve to exist, beats bulk content every time. That's not our opinion; it's Google's published spam policy."),
    ("What's the difference between the local pack and organic results?",
     "The local pack is the map with three businesses at the top of local searches — it's driven mostly by your Google Business Profile, reviews, and proximity. Organic results are the regular listings below, driven by your website's pages. They're different games with different levers, and a serious local strategy plays both."),
]

SEO_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1>SEO and <em>AEO</em> services in Sevierville &amp; East Tennessee</h1>
    {SPRINKLE}
    <p>SEO is how your business shows up when someone searches Google. AEO — answer engine optimization — is how you show up when someone asks ChatGPT or another AI assistant for a recommendation instead. Same goal, new referee. We do both at once, because the pages that win them are built the same way: specific, useful, and honest.</p>

    <h2>What is AEO, and why should you care?</h2>
    <p>AEO means structuring your website so AI assistants cite <em>you</em> when someone asks "who's a good marketing agency near Sevierville?" AI engines don't rank ten blue links — they give one answer, drawn from pages that answer questions directly and specifically. Getting into that answer is the new version of ranking first, and most of your competitors haven't even heard the term yet. Being early is the advantage. For the longer version, read our plain-English guide: <a href="/guides/what-is-aeo/">what is AEO?</a></p>

    <h2>How does the monthly program work?</h2>
    <p>You get a written content plan up front — every page we intend to build, what search it targets, and when it ships. Then, every month:</p>
    <ul class="checklist">
      {check_li("Three new pages: town pages for the places you serve, and guides that answer the questions your customers actually ask")}
      {check_li("Every page written from scratch — no swapped-city-name templates, ever")}
      {check_li("You review each page on a private preview link before it goes live")}
      {check_li("Sitemap, internal links, and AI-crawler files updated with every release")}
      {check_li("A plain-English monthly report: what shipped, what's ranking, what's next")}
    </ul>

    <h2>How long until SEO produces leads?</h2>
    <p>Wondering what this should cost? We wrote an honest guide to <a href="/guides/seo-cost-east-tennessee/">what SEO costs in East Tennessee</a>, including the red flags to watch for in anyone's proposal, ours included.</p>
    <p>Months, not days — usually three to six before the movement is obvious, faster in small-town markets like Dandridge and slower in crowded ones like <a href="/service-areas/knoxville/">Knoxville</a>. That runway is exactly why the roadmap exists: you can see the work compounding page by page instead of taking it on faith. Need the phone ringing before then? That's the case for running <a href="/services/digital-advertising/">ads</a> alongside — paid traffic now, free traffic forever after.</p>

    <h2>It starts with the site under the SEO</h2>
    <p>Publishing great pages on a slow, tangled website is pouring good water into a cracked well. If your current site can't support the program, we'll tell you before taking your money — <a href="/services/web-design/">rebuilding the foundation</a> first is cheaper than paying for SEO that can't work. And every lead the rankings produce should land in a <a href="/services/crm-implementation/">CRM</a>, or you're winning searches just to lose the follow-up.</p>
  </div>
</section>
""" + faq_html(SEO_FAQS, "SEO and AEO, without the snake oil") + cta_band(
    "See what searches you're missing",
    "Tell us your business and your towns. We'll look at what your customers search for, what you currently win, and send back the honest gap.")

# ============================================================ SERVICE AREAS HUB
AREAS_BODY = f"""<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h1>Serving East Tennessee, <em>from Kodak out</em></h1>
      {SPRINKLE}
      <p>Salt Services is based in Kodak, right where Sevier, Knox, and Jefferson counties meet — which puts most of East Tennessee within a half-hour handshake. Websites and SEO work travels anywhere, but this is home, and these are the markets we know street by street.</p>
    </div>
    <ul class="card-grid two">
      <li class="card">{icon('map')}
        <h3>Sevierville</h3>
        <p>Parkway retail, cabin companies, and the local businesses that serve Sevier County year-round — fifteen minutes from our door.</p>
        <a class="card-link" href="/service-areas/sevierville/">Marketing in Sevierville &rsaquo;</a>
      </li>
      <li class="card">{icon('map')}
        <h3>Knoxville</h3>
        <p>The big market. More customers, more competition — and more reward for businesses that get specific about who they serve.</p>
        <a class="card-link" href="/service-areas/knoxville/">Marketing in Knoxville &rsaquo;</a>
      </li>
      <li class="card">{icon('map')}
        <h3>Pigeon Forge</h3>
        <p>Shows and attractions strung along one long Parkway, where the event calendar decides when every ad dollar should run.</p>
        <a class="card-link" href="/service-areas/pigeon-forge/">Marketing in Pigeon Forge &rsaquo;</a>
      </li>
      <li class="card">{icon('map')}
        <h3>Gatlinburg</h3>
        <p>A walking town at the park entrance: storefronts, wedding chapels, cabins in the hills, and the craft studios out on Glades Road.</p>
        <a class="card-link" href="/service-areas/gatlinburg/">Marketing in Gatlinburg &rsaquo;</a>
      </li>
      <li class="card">{icon('map')}
        <h3>Maryville</h3>
        <p>Blount County's seat, joined at the hip to Alcoa, with the Cades Cove traffic rolling through on 321.</p>
        <a class="card-link" href="/service-areas/maryville/">Marketing in Maryville &rsaquo;</a>
      </li>
      <li class="card">{icon('map')}
        <h3>Dandridge</h3>
        <p>A courthouse town behind a TVA levee, with Douglas Lake's marinas and campgrounds on the other side.</p>
        <a class="card-link" href="/service-areas/dandridge/">Marketing in Dandridge &rsaquo;</a>
      </li>
    </ul>
    <div class="prose" style="margin-top:2rem">
      <h2>Also serving</h2>
      <p>Seymour, Jefferson City, Newport, and the rest of East Tennessee. Dedicated pages for these towns are on the way as part of our own monthly content program — the same one we <a href="/services/seo-aeo/">sell to clients</a>, practiced on ourselves. Don't see your town? <a href="/contact/">We almost certainly still serve it.</a></p>
    </div>
  </div>
</section>
""" + cta_band("Closer than you think",
               f"If you're anywhere in East Tennessee, we'll meet you at your shop, your job site, or a coffee shop in between. Call {PHONE} or start below.")

# ============================================================ SEVIERVILLE
SEV_FAQS = [
    ("Can you help my cabin rental company compete with the big booking sites?",
     "On the head terms — \"gatlinburg cabin rentals\" — honestly, no one outranks the giants quickly. But travelers also search specific things the big sites answer badly: pet-friendly cabins with fenced yards, cabins near a specific attraction, midweek winter deals. We win you those searches, then use your CRM to turn one-time guests into direct repeat bookings that pay no commission."),
    ("Do tourists actually use AI to plan Sevierville trips?",
     "More every season. People ask ChatGPT things like \"best pancakes in Sevierville\" or \"what should we do with kids near Dollywood?\" — and the AI answers by citing websites that answer clearly. Getting your business into those answers is exactly what our AEO work does."),
    ("My shop depends on foot traffic from the Parkway. Why do I need a website?",
     "Because the decision happens before the drive. Visitors plan from the cabin the night before — searching, checking maps, reading reviews. A thin web presence means you've lost them before they ever hit traffic. Your site and Google profile are the sign they see first."),
    ("Will you actually come to Sevierville, or is everything over Zoom?",
     "We'll be there in about fifteen minutes — Kodak is just up Highway 66. First meetings usually happen at your business, because seeing how customers actually reach you tells us more than any form."),
]

SEV_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1>Marketing agency serving <em>Sevierville, TN</em></h1>
    {SPRINKLE}
    <p>Sevierville sits in a strange, wonderful market: a county seat of under twenty thousand people that hosts millions of visitors a year on their way to Pigeon Forge, Gatlinburg, and the Smokies. That means two completely different customers — tourists planning from a cabin or a couch three states away, and locals who live here year-round — and most Sevierville businesses need to win both. We're fifteen minutes up Highway 66 in Kodak, and this is the market we know best.</p>

    <h2>Marketing to tourists is a different sport</h2>
    <p>Tourist money is searched for in advance. Families pick restaurants, attractions, and outfitters from the cabin the night before — on their phones, on Google Maps, and increasingly by just asking an AI assistant. Winning that moment takes a fast website that answers specific questions, a Google Business Profile with fresh reviews, and ads timed to the seasons — dialed up for summer and the fall color rush, trimmed back in the January lull. We build all three to work together, and we track it to actual calls and bookings, not clicks.</p>

    <h2>The year-round Sevierville economy matters just as much</h2>
    <p>Behind the Parkway there's a whole county of HVAC companies, dentists, realtors, landscapers, and shops that serve people who live here. For them the game is local search: showing up when somebody in a Sevierville zip code searches for what you do, answering the phone when they call, and following up when you can't. That's website, <a href="/services/seo-aeo/">SEO</a>, <a href="/services/crm-implementation/">CRM</a>, and <a href="/services/ai-implementation/">AI</a> working as one pipeline — our whole catalog, pointed at your block.</p>

    <h2>What we do for Sevierville businesses</h2>
    <ul class="checklist">
      {check_li("Websites built to win both tourist searches and local ones")}
      {check_li("Google and Meta ads with seasonal budgets that match visitor flow")}
      {check_li("AEO so AI trip-planners cite your business, not just the big aggregators")}
      {check_li("CRM and AI follow-up, because a lead answered in seconds books; one answered tomorrow already booked elsewhere")}
    </ul>
    <p>We serve all of Sevier County from here — <a href="/service-areas/pigeon-forge/">Pigeon Forge</a>, <a href="/service-areas/gatlinburg/">Gatlinburg</a> and Seymour included.</p>
  </div>
</section>
""" + faq_html(SEV_FAQS, "Sevierville questions we get asked") + cta_band(
    "Talk to a marketing team fifteen minutes away",
    "Tell us about your Sevierville business and we'll come back with a plan built for this market — tourist season, off season, and everything between.")

# ============================================================ KNOXVILLE
KNOX_FAQS = [
    ("Can a small business actually rank in a market as big as Knoxville?",
     "Yes — by refusing to compete for the whole city at once. \"Plumber Knoxville\" is a bloodbath, but \"tankless water heater installation Farragut\" is winnable in months. We stack up the specific wins — by neighborhood, by service, by question — until the broad terms start following. That's how small sites beat big budgets."),
    ("Knoxville has dozens of agencies. Why hire one from Kodak?",
     "Because at a lot of established agencies, a small business gets the junior team and the recycled strategy. We're young, we're twenty-five minutes east, and your account is genuinely important to us — the people you meet are the people doing the work. Ask any agency you're comparing: who, specifically, will touch my campaigns?"),
    ("How expensive are Google Ads in Knoxville?",
     "Meaningfully pricier than in the surrounding counties — legal, HVAC, and roofing clicks especially can run to painful numbers. That's not a reason to skip ads; it's a reason tracking matters more. When a click costs that much, knowing which keywords produce actual booked jobs is the whole game."),
    ("Do you work with businesses in Knoxville's suburbs?",
     "All of them — Farragut, Powell, Halls, Karns, Hardin Valley, and out to <a href=\"/service-areas/maryville/\">Maryville</a> and Oak Ridge. Suburb-level targeting is usually where we start anyway, because that's where the winnable searches are."),
]

KNOX_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1>Digital marketing for <em>Knoxville</em> businesses</h1>
    {SPRINKLE}
    <p>Knoxville is where East Tennessee's customers are — nearly a million people across the metro — and where its competition is. You're not up against four other plumbers like you would be in Dandridge; you're up against fifty, plus the private-equity rollups with billboards on I-40. Competing here on volume is a rich company's game. Competing on <em>specificity</em> is ours.</p>

    <h2>How a small business wins in a big market</h2>
    <p>You stop trying to be "the best in Knoxville" and start being the obvious choice for something narrower: a neighborhood, a service, a customer type. Search engines and AI assistants both reward the site that most precisely matches what was asked. A remodeler who owns "kitchen remodel Hardin Valley" beats a giant's generic page for that search every time — and twenty of those wins add up to a full calendar. That's the strategy we execute: page by page, suburb by suburb, question by question.</p>

    <h2>Everything gets measured, because everything here costs more</h2>
    <p>Knoxville clicks are expensive and Knoxville SEO takes longer — which makes flying blind the one unaffordable strategy. Every campaign we run is wired for tracking end to end:</p>
    <ul class="checklist">
      {check_li("Call tracking and form tracking on every campaign, tied to your CRM")}
      {check_li("Neighborhood-level ad targeting — Bearden is not Powell is not Farragut")}
      {check_li("Landing pages per service and suburb, not one generic page for the metro")}
      {check_li("Monthly reporting that names the number that matters: cost per booked job")}
    </ul>

    <h2>The follow-up edge is bigger in Knoxville</h2>
    <p>When a customer has fifty choices, they don't wait for a callback — they just dial the next listing. Speed is the cheapest advantage in a crowded market: a <a href="/services/crm-implementation/">CRM</a> that catches every lead and <a href="/services/ai-implementation/">AI</a> that responds in seconds means you win the jobs your slower competitors already paid to attract. Pair that with a <a href="/services/web-design/">site built to convert</a> and <a href="/services/seo-aeo/">content that compounds</a>, and the size of the market starts working for you instead of against you.</p>
  </div>
</section>
""" + faq_html(KNOX_FAQS, "Knoxville marketing, asked and answered") + cta_band(
    "Bring us your Knoxville market and we'll find the gap",
    "Tell us your industry and your part of town. We'll come back with the specific searches and neighborhoods we'd attack first — that plan is free either way.")

# ============================================================ PIGEON FORGE
PF_FAQS = [
    ("Rod Run weekends bring the Parkway to a standstill. Should my ads run then?",
     "Usually less than you'd think. During the spring and fall Rod Runs, the people already in town are stuck in traffic, and your cheapest customers are the ones who searched you before they left home. We push budget into the weeks before an event and trim it during, unless you sell something people buy on the spot."),
    ("Can a vacation rental in Pigeon Forge really get direct bookings?",
     "Yes, from repeat guests and from searches the big platforms answer badly. A guest who stayed once and liked it is the easiest booking you'll ever get, if you have their email and a site that takes a reservation without the platform fee. That's exactly the job we built the Downtown River Rentals site to do."),
    ("My show or attraction sells tickets online. What does a marketing agency add?",
     "Mostly the stretch before the purchase. Families compare three or four shows from the cabin the night before, so we build pages that answer what they're actually asking (run time, whether a toddler will sit through it, what dinner includes) and track which ads and searches end in a ticket sale."),
    ("Do you work with Pigeon Forge businesses that aren't tourist-facing?",
     "We do. Plenty of Pigeon Forge businesses mostly serve the people who live here and the cabin owners: cleaners, maintenance crews, property managers, contractors. For them it's local search and fast follow-up, and a CRM that keeps owner leads from getting buried under guest calls."),
]

PF_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1>Marketing for <em>Pigeon Forge</em> businesses</h1>
    {SPRINKLE}
    <p>Pigeon Forge is a city of about 6,000 people that gives directions by traffic light. Ask where a show or a pancake house is and you'll hear "between light 3 and light 4," because everything here lines up along five-plus miles of Parkway. That's the whole marketing problem in one picture: dozens of businesses on one road, competing for the same visitor in the same weekend, and most of those visitors decided where they're going before they turned off I-40.</p>

    <h2>Pigeon Forge runs on a calendar</h2>
    <p>Most towns have a busy season. Pigeon Forge has a schedule. Dollywood's openings and festivals, the spring and fall Rod Runs, Winterfest lights from November into February, holiday weekends: each one changes who's in town and what they're searching for. So a flat monthly ad budget is the most common money-waster we'd expect to find here. We plan spend around the calendar instead, heavier in the weeks when people are booking and lighter when they're already sitting in Parkway traffic.</p>

    <h2>Win the night-before search</h2>
    <p>A family in a cabin up on the ridge picks tomorrow's dinner show, mini golf course and breakfast spot on a phone after the kids are asleep. They type things like "dinner show pigeon forge with kids" or "breakfast near the island," and more of them ask ChatGPT the same question. The businesses that win that moment have a fast site that answers the exact question, current hours, real photos, and a stack of recent Google reviews. That's buildable, and it's where we'd start with most Parkway businesses.</p>
    <ul class="checklist">
      {check_li("Pages that answer the questions visitors type, written for your show, shop or restaurant")}
      {check_li("Google Business Profile cleanup, so hours and photos match what people find when they arrive")}
      {check_li("<a href='/services/seo-aeo/'>AEO</a> work so AI trip planners can name you, not just the big ticket sites")}
      {check_li("Ad budgets timed to the event calendar instead of spread evenly across the year")}
    </ul>

    <h2>Direct bookings for cabins and cottages</h2>
    <p>Rental owners here pay the booking platforms a cut of every stay. You can't skip the platforms entirely, and we won't tell you to. What you can do is own the second booking: collect the guest's email, follow up after checkout, and send them to a site of your own that takes the reservation. We built <a href="/work/">Downtown River Rentals</a>, riverside cottages a short walk off the Parkway, around exactly that job. The <a href="/services/crm-implementation/">CRM</a> side is what makes it work, because a returning guest you never contact again is just a platform customer.</p>

    <h2>When the phone rings during a rush</h2>
    <p>On a Saturday in October, nobody at a busy attraction or rental office is free to answer every call. Missed-call text-back and an <a href="/services/ai-implementation/">AI assistant</a> that answers the routine questions (parking, check-in time, pets) keep those callers from dialing the next listing. Kodak is close enough that we'll come set it up in person and train whoever answers your phones.</p>
  </div>
</section>
""" + faq_html(PF_FAQS, "What Pigeon Forge owners ask us") + cta_band(
    "Plan around the next big weekend",
    f"Tell us what you run on the Parkway and which weekends make your year. We'll come back with a calendar and a budget built around them. Or call {PHONE}.")

# ============================================================ GATLINBURG
GAT_FAQS = [
    ("Is marketing in Gatlinburg different from Pigeon Forge?",
     "Yes. Pigeon Forge visitors drive the Parkway from stop to stop, but Gatlinburg visitors park once and walk. So in Gatlinburg your sidewalk and your Google listing do the selling together, and searches lean on words like \"downtown\" and \"walking distance.\" We write pages for that."),
    ("Can you help a wedding chapel or elopement business book more couples?",
     "Yes, and it's one of the most search-driven businesses in town. Couples plan months out, compare packages online, and ask very specific questions about guest counts, outdoor ceremonies and what happens if it rains. Clear package pages, honest answers, and fast follow-up on every inquiry decide who books."),
    ("My shop is in the Arts and Crafts Community, not downtown. Is it worth marketing?",
     "More than downtown, honestly. Visitors don't stumble onto Glades Road the way they stumble onto the Parkway, so they have to find you before they drive out. A Google profile with good photos, your hours, and a page about what you make is often the difference between a planned stop and a missed one."),
    ("Can you reach Gatlinburg in person?",
     "Yes. We're in Kodak, on the same side of Sevier County, and we'd rather walk your shop or chapel than do the first meeting over a video call. Seeing how customers actually find you tells us more than any form."),
]

GAT_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1>Marketing for <em>Gatlinburg</em> shops and chapels</h1>
    {SPRINKLE}
    <p>Gatlinburg has about 3,600 residents and sits right at the edge of the most-visited national park in the country. Visitors park once, then walk the Parkway and River Road for the rest of the day, so a business here sells to people already on foot, already hungry, and checking their phones between storefronts. Your Google listing is effectively the second sign on your door.</p>

    <h2>A walking town searches differently</h2>
    <p>Someone standing near the Space Needle doesn't search "restaurant." They search "lunch downtown gatlinburg," "fudge near me," or ask an AI assistant what's open after 9 p.m. Those searches are decided by distance, current hours and fresh reviews more than by whoever has the prettiest homepage. For most downtown businesses the first job is the plain one: a Google Business Profile that's complete and correct, and a fast site that answers the question on a phone with one bar of signal. Rainy days help, too. When the trails are washed out, "things to do in gatlinburg when it rains" picks up, and an indoor attraction with a page answering that question gets the crowd.</p>

    <h2>Wedding chapels live and die on search</h2>
    <p>Gatlinburg is one of the best-known places in the South to get married, which means a lot of chapels chasing the same couples. Couples book months ahead and compare packages line by line. They want prices or at least ranges, photos of the actual space, guest limits, and what happens if it rains on an outdoor ceremony. Chapels that answer all of that in writing, and reply to an inquiry the same hour, take the booking. Chapels that say "call for details" get skipped. A <a href="/services/crm-implementation/">CRM</a> with automatic replies and a follow-up sequence is where we'd start, with <a href="/services/seo-aeo/">package pages</a> built for the searches couples run.</p>

    <h2>Beyond downtown: Glades Road and the cabin hills</h2>
    <p>Half of Gatlinburg's business isn't on the main strip. The Arts and Crafts Community loop off Glades Road has potters, woodworkers, painters and candle makers who need visitors to plan a drive out. The hills above town are full of rental cabins, and their owners need two things: guests, and reliable people to clean and fix things between stays. Those businesses depend on being found before anyone leaves the cabin, which makes <a href="/services/web-design/">a site</a> and search presence matter more out there than downtown.</p>
    <ul class="checklist">
      {check_li("Google Business Profile setup and cleanup for walk-in shops and restaurants")}
      {check_li("Package and FAQ pages for chapels, cabins and attractions")}
      {check_li("Instant replies and follow-up for wedding and booking inquiries")}
      {check_li("Pages that put an off-strip business on a visitor's plan before they drive")}
    </ul>
  </div>
</section>
""" + faq_html(GAT_FAQS, "Gatlinburg questions, answered") + cta_band(
    "Show us where your customers find you",
    f"Downtown storefront, chapel or a studio up Glades Road, tell us what you run. We'll look at what visitors search before they reach you and send back a plan. Or call {PHONE}.")

# ============================================================ GUIDE: SEO COST
SEO_COST_FAQS = [
    ("How much does SEO cost per month for a small business?",
     "Most small local businesses end up paying somewhere in the hundreds to low thousands per month for an ongoing program. In Ahrefs' poll of SEO providers, the most common monthly retainer was $501 to $1,000. Where you land depends on how many pages and towns need work and how crowded your search results are."),
    ("Is SEO cheaper in a small town than in Knoxville?",
     "Usually the work to win is smaller. A Dandridge or Jefferson City business is often competing with a handful of rivals, while a Knoxville roofer is up against dozens plus national chains. Fewer pages and less time get you to page one, so the total cost tends to be lower even if the monthly rate is similar."),
    ("Can I do SEO myself instead of paying someone?",
     "Some of it, yes. Claiming and filling out your Google Business Profile, asking every happy customer for a review, and writing a clear page for each service you offer cost nothing but time. Paying someone makes sense when you don't have that time, or when the technical side of your site is holding you back."),
    ("Is cheap SEO worth it?",
     "Rarely. A $99-a-month package can't pay for anyone to write real pages for your business, so it usually means automated reports, directory submissions, or bought links. Google's spam policies specifically target link schemes and mass-produced pages, so cheap SEO can cost you rankings you already have."),
]

SEO_COST_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1>What does SEO cost in <em>East Tennessee</em>?</h1>
    {SPRINKLE}
    <p class="hero-note" style="color:inherit">By Franklin Darnell, Salt Services &middot; Kodak, TN &middot; November 2026</p>
    <p>For a small East Tennessee business, an ongoing SEO program usually runs from a few hundred dollars to a couple thousand a month, and a one-time cleanup or rebuild is priced as a project. That's a wide range on purpose. A Sevierville coffee shop and a Knoxville personal injury firm both "need SEO," but they're buying very different amounts of work. Here's what moves the price, and what to watch for before you sign anything.</p>

    <h2>What you're actually paying for</h2>
    <p>SEO is labor. Google doesn't charge for organic rankings, so every dollar goes to someone's time. In a local program that time usually goes to four things:</p>
    <ul class="checklist">
      {check_li("Writing new pages: one per service and per town you want to win, each one different")}
      {check_li("Fixing the site underneath: speed, structure, schema markup, broken pages")}
      {check_li("Your Google Business Profile and reviews, which decide the map results")}
      {check_li("Reporting, so you can see which searches moved and which pages brought calls")}
    </ul>
    <p>If a proposal can't tell you how its hours split across those, ask. "Ongoing optimization" with no list of deliverables is where small-business money disappears.</p>

    <h2>The four ways agencies price it</h2>
    <p><strong>Monthly retainer.</strong> The most common setup. In <a href="https://ahrefs.com/blog/seo-pricing/" rel="noopener">Ahrefs' poll of 439 SEO providers</a>, most charged a monthly retainer, and the single most common band was $501 to $1,000 a month. Agencies and consultants tended to sit higher than freelancers.</p>
    <p><strong>Project price.</strong> A fixed fee for a defined job, such as an audit, a site migration or a batch of pages. Good when you know exactly what's broken.</p>
    <p><strong>Hourly.</strong> Common for consultants and for one-off advice. Fine for a second opinion, hard to budget for an ongoing program.</p>
    <p><strong>"Pay for rankings."</strong> You pay only when a keyword hits page one. It sounds safe. In practice the provider picks keywords that are easy to rank and nobody searches, and you pay for trophies.</p>

    <h2>Why East Tennessee can cost less than a big metro</h2>
    <p>Price follows competition. Winning "plumber Knoxville" means beating dozens of plumbers plus the national lead-gen sites, which takes a lot of pages and a long time. Winning "plumber <a href="/service-areas/dandridge/">Dandridge</a>" might take a few strong pages and a well-kept Google profile. Most of the towns around here are in the second group, and that's good news for a local business. The exception is tourism around Pigeon Forge and Gatlinburg, where you're competing with booking giants and ticket sites on the broad searches. There, the affordable play is the narrower question those giants answer badly.</p>

    <h2>Red flags in an SEO proposal</h2>
    <p>Google publishes its own advice on hiring an SEO, and it says plainly that <a href="https://developers.google.com/search/docs/fundamentals/do-i-need-seo" rel="noopener">no one can guarantee a #1 ranking</a>. Walk away from:</p>
    <ul class="checklist">
      {check_li("Ranking guarantees, especially &ldquo;page one in 30 days&rdquo;")}
      {check_li("Link packages (&ldquo;500 backlinks&rdquo;), which Google's spam policies treat as link schemes")}
      {check_li("Long contracts with no written list of what gets done each month")}
      {check_li("The agency owning your Google Business Profile, analytics or website instead of you")}
    </ul>

    <h2>When SEO isn't worth paying for yet</h2>
    <p>If your website is slow, thin or a single page, SEO on top of it is wasted money; fix <a href="/services/web-design/">the site</a> first. If you need calls this month, <a href="/services/digital-advertising/">paid ads</a> work faster and SEO can follow. And if leads already come in but nobody calls them back, more traffic won't help. That's a follow-up problem, and a <a href="/services/crm-implementation/">CRM with missed-call text-back</a> is the cheaper fix.</p>

    <h2>How we price it at Salt Services</h2>
    <p>We quote a flat monthly price in writing after a short call, based on how many towns and services you need to win. Our <a href="/services/seo-aeo/">monthly program</a> builds three new pages a month, every page written from scratch and approved by you on a preview link before it goes live, plus a plain-English report each month. You're reading one of those pages right now: this guide is part of the same program, run on our own site.</p>
  </div>
</section>
""" + faq_html(SEO_COST_FAQS, "SEO cost questions") + cta_band(
    "Get a real number for your business",
    f"Tell us your business and the towns you serve. We'll look at who you're up against and send a flat written quote. Or call {PHONE}.")

GUIDE_SEO_COST_LD = {
    "@context": "https://schema.org",
    "@type": "Article",
    "headline": "What does SEO cost in East Tennessee?",
    "description": "What small businesses in East Tennessee typically pay for SEO, how agencies price it, and the red flags to avoid.",
    "author": {"@type": "Person", "name": "Franklin Darnell", "worksFor": {"@id": "https://www.saltservicesusa.com/#business"}},
    "publisher": {"@id": "https://www.saltservicesusa.com/#business"},
    "datePublished": "2026-11-05",
    "mainEntityOfPage": "https://www.saltservicesusa.com/guides/seo-cost-east-tennessee/",
}

# ============================================================ MARYVILLE
MARY_FAQS = [
    ("Should my site say Maryville or Alcoa?",
     "Both, if you serve both. Customers treat them as one place, but Google reads them as two city names, and someone searching \"alcoa tn electrician\" may never see a page that only says Maryville. Your Google Business Profile can only sit at one address, so the website is where you claim the rest of your area."),
    ("Is Kodak too far away to work with a Blount County business?",
     "No. It's a drive across Sevier County and into Blount, and we make it for first meetings and setup days. Most of the work after that happens on preview links and phone calls, so where we sit matters less than how fast we answer."),
    ("Do you work with manufacturers and suppliers, not just shops?",
     "Yes. A supplier's website has a different job: it has to answer a purchasing manager's questions about materials and turnaround before anyone picks up the phone. We built that kind of working site for <a href=\"/work/\">Colortec Powder Coating</a>, which serves industrial contractors as well as one-part customers."),
    ("Can you help Townsend cabins and outfitters too?",
     "Yes, Townsend is Blount County and a short drive past Maryville. The visitor there plans differently from a Gatlinburg visitor, slower and more outdoorsy, so the pages and the searches we'd chase are different too."),
]

MARY_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1>Marketing for <em>Maryville</em> and Blount County businesses</h1>
    {SPRINKLE}
    <p>Maryville is the Blount County seat, with 31,907 people at the 2020 census, and it runs into Alcoa so completely that most customers couldn't point to the city line. They shop in one, work in the other, and fly out of McGhee Tyson in Alcoa. For a local business that's mostly a good thing. It does create one search problem worth fixing early, and it's the first thing we'd look at on your site.</p>

    <h2>Two city names, one set of customers</h2>
    <p>Google treats Maryville and Alcoa as separate places. A homeowner in Alcoa typing "roof repair alcoa tn" gets results weighted toward Alcoa, even if your shop is two miles away on the Maryville side. Your Google Business Profile can only sit at one address. So your website has to do the rest: a clear page for each service, and plain mention of every place you actually drive to, from Alcoa out to Friendsville, Louisville, Rockford and Walland. Only the towns you'd really take a job in. Listing forty towns you never visit is how sites end up looking like spam.</p>

    <h2>The Cades Cove traffic goes right through town</h2>
    <p>Blount County has its own side of the Smokies. Visitors headed for Townsend and Cades Cove come out of the airport or off Pellissippi and drive US 321 through Maryville, and a lot of them stop for groceries, gas, a meal or gear on the way. These aren't Parkway visitors. They're campers and families tubing the Little River, and they search for things like "breakfast before cades cove" or "camping supplies maryville tn." A Maryville restaurant or outfitter with a page answering that exact question, and accurate hours on its Google profile, catches people the Gatlinburg crowd never reaches.</p>

    <h2>Knoxville agencies are close. Specific beats close.</h2>
    <p>Maryville owners have plenty of Knoxville agencies a short drive up Alcoa Highway, and some of them do good work. The thing to ask any of them, us included, is whether your pages will read like they were written about Blount County or about "the greater Knoxville area." Customers here notice the difference, and so do search engines. Your pages should talk about Blount County the way your customers do.</p>

    <h2>What we'd set up first</h2>
    <ul class="checklist">
      {check_li("A Google Business Profile that's complete, with service areas covering both Maryville and Alcoa")}
      {check_li("One page per service, written for the Blount County customer, not the whole metro")}
      {check_li("<a href='/services/crm-implementation/'>CRM setup</a> with missed-call text-back, so a homeowner calling three contractors hears from you first")}
      {check_li("Pages for the Townsend-bound visitor if you sell anything they'd stop for on 321")}
    </ul>
    <p>If you serve the Knoxville side too, our <a href="/service-areas/knoxville/">Knoxville page</a> explains how we handle a crowded metro. Out here the work is usually smaller and the wins come sooner.</p>
  </div>
</section>
""" + faq_html(MARY_FAQS, "Maryville and Alcoa questions") + cta_band(
    "Tell us which side of the city line you're on",
    f"Send us your business and the parts of Blount County you serve. We'll show you which searches you're missing and what we'd fix first. Or call {PHONE}.")

# ============================================================ DANDRIDGE
DAN_FAQS = [
    ("Does a Dandridge business even need SEO?",
     "Usually less of it than a city business does. With a handful of competitors, a complete Google profile, steady reviews and a real page for each service is often enough to show up first. We'd tell you if that's all you need. Our guide to <a href=\"/guides/seo-cost-east-tennessee/\">what SEO costs in East Tennessee</a> explains why small towns tend to cost less."),
    ("My business slows down when the lake drops. What should marketing do in winter?",
     "Spend less, and use the quiet months to build. Winter is when we'd write the pages, clean up your Google profile and set up follow-up for past customers, so it's all working when people start planning lake trips again. Ad money is better saved for the weeks before the season than spread across the months nobody's searching."),
    ("Will you meet with us in Dandridge?",
     "Yes. Kodak is about twenty-five minutes from the courthouse square, and we'd rather see your shop, marina or office in person than start on a video call."),
    ("Should I advertise to the people coming off I-40?",
     "Only if you sell what a traveler needs in the next hour: food, fuel, a room, a tire. For those businesses a well-kept Google profile does most of the work, because people find you on a map, not through an ad. Everyone else is better off spending on the people who live in Jefferson County."),
]

DAN_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1>Marketing for <em>Dandridge</em> and Douglas Lake businesses</h1>
    {SPRINKLE}
    <p>Dandridge is a town of a little over 3,000 people that calls itself the second-oldest town in Tennessee. It was named for Martha Dandridge Washington, and its historic downtown sits behind a TVA levee, built when Douglas Dam went in, that keeps Douglas Lake out of downtown. That one picture explains most of the local economy: the Jefferson County seat on one side of the levee, a lake full of boats, campers and fishing tournaments on the other.</p>

    <h2>A county seat with a lake attached</h2>
    <p>The courthouse side runs year-round. Lawyers, title companies, insurance agents, contractors, salons and the shops on Main Street mostly serve people who live in Jefferson County, and their customers search like locals: "dandridge tn lawyer," "hair salon near me," or a business name they heard at church. The lake side runs on the calendar. Marinas, campgrounds, rentals and fishing guides are busy in summer, and TVA draws Douglas down hard in the fall and winter. Those two halves need different marketing, and plenty of Dandridge businesses have a foot in both.</p>

    <h2>Four competitors, not fifty</h2>
    <p>In Knoxville a plumber is up against dozens of other plumbers and the national lead sites. In Dandridge it might be three or four, and some of them don't have a website at all. So the plan is smaller and cheaper. A complete Google Business Profile with real photos, a steady stream of reviews, and one clear page per service will put a lot of Dandridge businesses at the top without any ads. Name the places you actually serve too: White Pine, Jefferson City, the lake communities. People there search "near me" and see whoever told Google where they work.</p>

    <h2>Following up when you're out on the water</h2>
    <p>Most businesses here are run by the owner, and the owner is busy doing the work: on a job site, under a boat, or guiding a client on the lake. A missed call on a Saturday in June is often a lost customer, because the caller just tries the next number. A <a href="/services/crm-implementation/">CRM with missed-call text-back</a> sends them a text back within seconds, saying you saw the call and will get back to them, and keeps every lead in one list you can work through that evening. For a one- or two-person business, that one setting can do more than a new ad campaign.</p>
    <ul class="checklist">
      {check_li("Google Business Profile cleanup, with hours that change when your season does")}
      {check_li("Service pages for the Jefferson County customer, plus lake pages if you serve boaters and campers")}
      {check_li("Missed-call text-back and a simple pipeline, set up in person")}
      {check_li("Off-season review requests and past-customer follow-up, so spring starts busy")}
    </ul>
  </div>
</section>
""" + faq_html(DAN_FAQS, "Dandridge owners ask us") + cta_band(
    "Twenty-five minutes from the courthouse square",
    f"Tell us what you run in Dandridge or on the lake and when your busy season starts. We'll come back with a plan sized for a small town. Or call {PHONE}.")

# ============================================================ GUIDE: WHAT IS AEO
AEO_FAQS = [
    ("Is AEO the same thing as GEO?",
     "Close enough. GEO stands for generative engine optimization, and people use it for the same work: getting named and cited by AI tools. You'll also see \"AI SEO\" and \"LLM optimization.\" Different labels, same job."),
    ("How long does AEO take to work?",
     "It depends on how the AI tool gets its information. Tools that search the live web, like Google's AI Overviews, Perplexity and ChatGPT search, can pick up a new page once it's indexed, often within weeks. What a model knows without searching only changes when the model is retrained, which can take months, and you can't speed that up."),
    ("Does a small local business really need AEO?",
     "If customers ask AI tools for local recommendations, yes, and more of them do every month. The good news is that the local version is mostly work you should already be doing: a complete Google Business Profile, honest reviews, and a website that answers questions plainly."),
    ("Should I block AI crawlers to protect my content?",
     "For most local businesses, no. Blocking them means AI tools can't read your pages when someone asks about you. Google says blocking its Google-Extended token doesn't affect your regular search rankings, so that choice is available if you want it, but for a business that wants customers, being readable is the point."),
]

AEO_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1>What is <em>AEO</em>? A plain answer for local businesses</h1>
    {SPRINKLE}
    <p class="hero-note" style="color:inherit">By Franklin Darnell, Salt Services &middot; Kodak, TN &middot; December 2026</p>
    <p>AEO, short for answer engine optimization, is the work of getting your business named, and your website cited, when someone asks an AI tool a question instead of scrolling through Google results. The answer engines are tools like ChatGPT, Perplexity, Claude, Gemini, Microsoft Copilot, and the AI Overviews at the top of many Google searches. When someone asks one of them "who does good gutter work near Sevierville?", it gives one answer with a few names in it. AEO is about being one of those names.</p>

    <h2>How an AI tool decides who to mention</h2>
    <p>When an answer engine gets a question it can't answer from memory, it runs a search, reads a handful of pages, and writes an answer from what it found, usually with links to its sources. That means two things matter. Your page has to be findable in the first place, which is ordinary SEO. And it has to say the answer clearly enough to quote. A page that says "We install gutter guards in Sevier and Jefferson counties, usually within two weeks of the estimate" gives the AI something to repeat. A page that says "quality solutions for all your exterior needs" gives it nothing.</p>
    <p>For local questions, your Google Business Profile matters as much as your website. Google's own AI answers lean on the same business information that powers the map results: your category, your hours, your reviews and what reviewers say about you.</p>

    <h2>AEO and SEO are mostly the same work</h2>
    <p>Google says this outright. Its guide to <a href="https://developers.google.com/search/docs/appearance/ai-features" rel="noopener">AI features and your website</a> tells site owners that the same SEO basics apply to AI Overviews, and that there are no special extra steps for them. The difference is in how you measure the result. SEO is judged by rankings and clicks. AEO is judged by whether you get named, and a lot of the time nobody clicks at all: they read the answer and call the business it mentioned. So if someone offers you "AEO" as a secret, separate service with its own price tag, ask what they'd do differently from good SEO. Usually the honest answer is "not much."</p>

    <h2>What actually helps</h2>
    <ul class="checklist">
      {check_li("Answer the question in the first sentence under every heading, then explain. AI tools quote first sentences.")}
      {check_li("Keep your business name, phone, hours and service towns identical on your site, your Google profile and every directory")}
      {check_li("Let AI crawlers in. Check your robots.txt; ours allows GPTBot, ClaudeBot, PerplexityBot and the rest by name")}
      {check_li("Add schema markup (LocalBusiness, FAQ, Article) so machines can read who you are without guessing")}
      {check_li("Set up Bing Webmaster Tools too, since Microsoft Copilot answers from Bing's index")}
      {check_li("Ask every happy customer for a Google review, in their own words")}
    </ul>

    <h2>What doesn't, or isn't proven</h2>
    <p>You'll hear about llms.txt, a short file that summarizes your site for AI tools. It's a proposed format from 2024, not an official standard, and no one can show you it moves results. We publish <a href="/llms.txt">one on our own site</a> anyway because it takes ten minutes. Beyond that, skip anything that looks like a shortcut. Fake reviews, paid "mentions" on low-quality sites, and hundreds of AI-written pages with town names swapped all fall under Google's spam policies, and the AI tools that search the web inherit Google's and Bing's view of which sites to trust.</p>

    <h2>How to check whether AI tools mention you</h2>
    <p>Write down five or six questions a customer would really ask, with your town in them. "Who's a good roofer in Maryville?" "Where can I get my boat serviced near Dandridge?" Ask each one in a fresh chat in ChatGPT, Perplexity, Gemini and Claude, and note two things: were you named, and was your website linked as a source. Answers change from one chat to the next, so one check tells you little. Do it once a month and watch the trend. That's the same checklist we put in our own clients' monthly reports.</p>

    <h2>Where Salt Services comes in</h2>
    <p>Our <a href="/services/seo-aeo/">SEO and AEO program</a> builds three new pages a month, each one written to answer a real question plainly, with schema markup and AI-crawler files updated every release. This guide is one of those pages, built for our own site. And when an AI tool does send someone your way, the next job is answering them fast. That's where a <a href="/services/crm-implementation/">CRM</a> and <a href="/services/ai-implementation/">AI that replies in seconds</a> come in, because a caller who gets voicemail asks the AI for the next name.</p>
  </div>
</section>
""" + faq_html(AEO_FAQS, "AEO questions") + cta_band(
    "Find out what AI tools say about you",
    f"Tell us your business and your towns. We'll ask the AI tools your customers use and show you where you stand. Or call {PHONE}.")

GUIDE_AEO_LD = {
    "@context": "https://schema.org",
    "@type": "Article",
    "headline": "What is AEO? A plain answer for local businesses",
    "description": "What answer engine optimization means, how AI tools pick which businesses to mention, and what a local business can do about it.",
    "author": {"@type": "Person", "name": "Franklin Darnell", "worksFor": {"@id": "https://www.saltservicesusa.com/#business"}},
    "publisher": {"@id": "https://www.saltservicesusa.com/#business"},
    "datePublished": "2026-12-05",
    "mainEntityOfPage": "https://www.saltservicesusa.com/guides/what-is-aeo/",
}

# ============================================================ CORALINE
CORALINE_FAQS = [
    ("Is there a free trial?",
     "Yes. Every plan has a free 14-day trial. You add a card to start, nothing is charged until the trial ends, and you can cancel before then. Texting customers from your own business number starts once the phone carriers approve your number, which usually takes two to three weeks."),
    ("Do I have to set Coraline up myself?",
     "No. You can set it up yourself during the free trial, or we set it up for you: a pipeline built around how you sell, your contacts moved over, your website forms and business number connected, and your team trained. A simple setup can go live in as little as three days."),
    ("What does Coraline cost?",
     "There are three plans: Starter at $99 a month, Growth at $297 and Pro at $497, with a one-time setup of $1,000, $1,500 or $2,500, half off this winter. Paying for a year up front gets you two months free. Every plan includes some texting and calling each month. Anything past that comes out of a prepaid balance, and you'll have both numbers in writing before we start."),
    ("Will my customers see the name Coraline?",
     "No. Your texts and emails go out under your business name, from your business number. Your customers only ever see you."),
    ("Does Coraline work on a phone?",
     "Yes. It runs on a laptop, an iPhone or an iPad, and you can add it to your home screen like an app. A version for the App Store is on the way."),
    ("Will Coraline work with my existing website?",
     "Yes. Coraline's forms and website chat go on any site, including ones we didn't build. Every form fill and chat lands in the same inbox as your calls and texts."),
    ("Do I need Coraline to work with Salt Services?",
     "No. Our web design, SEO and advertising work stands on its own. Coraline is what we recommend when a business needs a CRM, because we wrote it and we run our own business on it."),
]

CORALINE_BODY = f"""<section class="hero">
  <div class="wrap">
    <img class="product-logo" src="/images/coraline-logo.svg" alt="" width="72" height="72">
    <span class="hero-kicker">Coraline &middot; the CRM we built in Kodak, TN</span>
    <h1>One login for your <span class="accent">whole</span> pipeline.</h1>
    {SPRINKLE}
    <p class="lead">Coraline is the CRM Salt Services wrote and runs its own business on. Calls, texts, email, website forms and Google reviews land in one inbox. Every job moves down one pipeline, and the follow-ups go out without anyone having to remember them.</p>
    <p>
      <a class="btn btn-accent" href="https://my.saltservicesusa.com/start/?plan=growth">Start your free 14-day trial</a>
      <a class="btn btn-ghost" href="/contact/#form">Have us set it up</a>
    </p>
    <p class="hero-note">Plans from $99 a month. Setup is half off this winter, from $500, and a simple one can be live in as little as three days.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>What's inside</h2>
      {SPRINKLE}
      <p>Most small businesses glue four or five apps together and still copy things by hand. Coraline is one system, and we can change it when your business needs something it doesn't do yet.</p>
    </div>
    <ul class="card-grid">
      <li class="card">{icon('crm')}
        <h3>One inbox</h3>
        <p>Website forms, calls, texts, email and Google reviews in one list, answered from your business number on a laptop or a phone.</p>
      </li>
      <li class="card">{icon('ads')}
        <h3>Follow-up that runs itself</h3>
        <p>A missed call gets a text back within seconds. Follow-ups go out by text and email, and reminders keep coming back until someone makes the call.</p>
      </li>
      <li class="card">{icon('map')}
        <h3>Pipeline and calendar</h3>
        <p>Every job from new lead to won, with the next step on every card and estimate visits on a shared calendar.</p>
      </li>
      <li class="card">{icon('web')}
        <h3>Contracts and reviews</h3>
        <p>Customers sign on their phone. When the job's done, one tap sends a review request, with up to two polite reminders.</p>
      </li>
      <li class="card">{icon('ai')}
        <h3>A built-in assistant</h3>
        <p>Ask it who's waiting on a callback and it answers from your own records. It also answers chats on your website and hands off to a person.</p>
      </li>
      <li class="card">{icon('seo')}
        <h3>Reports</h3>
        <p>Where your leads came from and what's still open, without exporting a spreadsheet.</p>
      </li>
    </ul>
    <p class="trial-row"><a class="btn btn-accent" href="https://my.saltservicesusa.com/start/?plan=growth">Start your free 14-day trial</a><span>No charge for 14 days. Cancel any time before then.</span></p>
  </div>
</section>

<section class="section section-alt" id="screens">
  <div class="wrap">
    <div class="section-head">
      <h2>Five things Coraline does for a small business</h2>
      {SPRINKLE}
      <p>These are real Coraline screens, shown with a sample lawn company. They're the five things that make the biggest difference for a crew that's busy doing the work.</p>
    </div>
    """ + sw_feature("Never miss a lead", "A missed call gets a text back in seconds",
               "When you're on a roof or under a sink, the caller hears back from your business number before they dial the next company. Their reply lands in one inbox with your calls, emails, website forms and chats, instead of getting buried in someone's personal phone.",
               ["Missed-call text-back, day or night",
                "Calls, texts, email, forms and chat in one list",
                "Answer from a laptop, iPhone or iPad, from your business number"],
               '<a class="card-link" href="https://my.saltservicesusa.com/start/?plan=growth">Try it free for 14 days &rsaquo;</a>', f'<div class="shot-stack">{SHOT_CRM}' + phone_shot("crm-phone.webp", "The Coraline inbox on an iPhone", 780, 1688, "shot-overlap") + '</div>') + """
    """ + sw_feature("Your schedule", "See the whole month, and let customers book the open times",
               "Estimates, installs and phone calls sit on one calendar, each in its own color. Hide the ones you don't need or look at one at a time. Customers pick a time from your booking page, and a reminder goes out the day before.",
               ["A color for every calendar, with show and hide",
                "A booking page that keeps to your hours and leaves a gap between jobs",
                "Text reminders the day before, so fewer people forget"],
               '<a class="card-link" href="https://my.saltservicesusa.com/start/?plan=growth">Try it free for 14 days &rsaquo;</a>', '<div class="shot-stack">' + shot("cor-calendar.webp", "The Coraline calendar for a sample lawn company: a month of installs, estimates and phone calls, each calendar in its own color", "", 1600, 1000) + phone_shot("cor-calendar-phone.webp", "The Coraline calendar on an iPhone: colored dots for each booked day and the list for the chosen day", 780, 1688, "shot-overlap shot-left") + '</div>', flip=True) + """
    """ + sw_feature("Every job", "Every job, from the first call to paid",
               "Each lead is a card that moves across the board: new, quoted, accepted, scheduled, won. You see what every job is worth and what has to happen next, so a quote doesn't sit for two weeks because nobody remembered it.",
               ["What's open, and what it's worth",
                "The next step and its date on every card",
                "Call the customer straight from the card"],
               '<a class="card-link" href="https://my.saltservicesusa.com/start/?plan=growth">Try it free for 14 days &rsaquo;</a>', shot("crm-pipeline.webp", "The Coraline pipeline for a sample lawn company: jobs moving from new lead to quote sent, accepted, scheduled and won", "", 1600, 1000)) + """
    """ + sw_feature("Follow-up", "Follow-ups that send themselves",
               "Most jobs are lost to silence, not to price. Coraline sends the thank-you to a new lead, the nudge two days after a quote and the reminder before a visit, written in your words. You can see how many people each one is waiting on.",
               ["Texts new website leads back within a minute",
                "Nudges quotes that haven't been answered",
                "Checks in with leads that went quiet"],
               '<a class="card-link" href="https://my.saltservicesusa.com/start/?plan=growth">Try it free for 14 days &rsaquo;</a>', shot("cor-automations.webp", "Coraline automations for a sample lawn company: text back new leads, follow up on estimates, remind before appointments, ask for reviews and check in on quiet leads", "", 1600, 1000), flip=True) + """
    """ + sw_feature("Reviews", "More five-star reviews, without the awkward ask",
               "When a job's done, one tap sends the customer your Google review link by text or email, with up to two polite reminders. You can see how many people you asked, how many opened the link and how your rating is moving.",
               ["Ask by text or email in one tap",
                "Up to two polite reminders, then it stops",
                "See who opened the link"],
               "", shot("cor-reviews.webp", "Coraline reviews for a sample lawn company: 64 customers asked, 64 percent opened the link, a 4.8 star rating and new five-star reviews", "", 1600, 1000)) + f"""
    <p class="trial-row"><a class="btn btn-accent" href="https://my.saltservicesusa.com/start/?plan=growth">Try all five free for 14 days</a><a class="card-link" href="#pricing">See the plans &rsaquo;</a></p>
    <p class="sw-who" style="text-align:center;margin-top:1rem">More screens on our <a href="/software/#crm">software page</a>.</p>
  </div>
</section>

<section class="section section-alt" id="pricing">
  <div class="wrap">
    <div class="section-head">
      <h2>What does Coraline cost?</h2>
      {SPRINKLE}
      <p>One flat monthly price for your business, not a charge for every person who logs in. Pay for a year up front and you get two months free. We set it up for you either way.</p>
      <p class="winter-deal"><b>Winter offer:</b> half off setup on every plan.</p>
    </div>
    <ul class="card-grid">
      <li class="card price-card">
        <h3>Starter</h3>
        <p class="price-tag">$99<span class="per">/month</span></p>
        <p class="price-year">or $990 a year, two months free</p>
        <p class="price-note">Setup <s>$1,000</s> <b class="price-deal">$500 this winter</b> &middot; up to 3 users<br>For a small crew that keeps missing calls.</p>
        <ul class="checklist">
          {check_li("One inbox for calls, texts, email and website forms")}
          {check_li("Your business number, with missed-call text-back")}
          {check_li("Contacts, a pipeline, tasks and reminders")}
          {check_li("A calendar with an online booking page")}
          {check_li("Review requests, with follow-ups")}
          {check_li("$10 of texts and calls included each month")}
        </ul>
        <a class="btn btn-navy" href="https://my.saltservicesusa.com/start/?plan=starter">Try Starter free for 14 days</a>
      </li>
      <li class="card price-card price-featured">
        <span class="price-badge">Our recommendation</span>
        <h3>Growth</h3>
        <p class="price-tag">$297<span class="per">/month</span></p>
        <p class="price-year">or $2,970 a year, two months free</p>
        <p class="price-note">Setup <s>$1,500</s> <b class="price-deal">$750 this winter</b> &middot; up to 10 users<br>For a business with a crew, an office and a sales process.</p>
        <ul class="checklist">
          {check_li("Everything in Starter")}
          {check_li("Follow-ups by text and email that send themselves")}
          {check_li("As many pipelines and calendars as you need")}
          {check_li("Contracts your customers sign on their phone")}
          {check_li("Bulk texts and email")}
          {check_li("Social media planner, comments and approvals")}
          {check_li("Website chat answered by the assistant")}
          {check_li("Call recording and reports")}
          {check_li("$25 of texts and calls included each month")}
        </ul>
        <a class="btn btn-accent" href="https://my.saltservicesusa.com/start/?plan=growth">Try Growth free for 14 days</a>
      </li>
      <li class="card price-card">
        <h3>Pro</h3>
        <p class="price-tag">$497<span class="per">/month</span></p>
        <p class="price-year">or $4,970 a year, two months free</p>
        <p class="price-note">Setup <s>$2,500</s> <b class="price-deal">$1,250 this winter</b> &middot; unlimited users<br>For an owner who wants the whole front office in one place.</p>
        <ul class="checklist">
          {check_li("Everything in Growth")}
          {check_li("An assistant that answers from all your records")}
          {check_li("Connections to the other software you use")}
          {check_li("Up to 5 business numbers")}
          {check_li("Priority support and a monthly check-in")}
          {check_li("$50 of texts and calls included each month")}
        </ul>
        <a class="btn btn-navy" href="https://my.saltservicesusa.com/start/?plan=pro">Try Pro free for 14 days</a>
      </li>
    </ul>
    <div class="prose" style="margin-top:2rem">
      <p>Setup covers building your pipeline, moving your contacts over, connecting your website forms and business number, and training your team. A simple setup can go live in as little as three days. One with several pipelines, or a connection to software you already use, takes longer, and we'll quote it before we start.</p>
      <p>Every plan starts with a free 14-day trial. You add a card to start, nothing is charged until day 15, and you can cancel before then. Set it up yourself, or <a href="/contact/#form">have us set it up for you</a>.</p>
      <p>Texts, calls and assistant replies past what your plan includes come out of a prepaid balance. You top it up, or set it to refill itself, and you can see every charge. There's no hourly meter running on our time.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap prose">
    <h2>Software plus the people who wrote it</h2>
    <p>Plenty of CRMs can do this on paper. The difference with Coraline is who's behind it. We wrote it, so when your business needs something changed, we change it ourselves instead of opening a ticket with a help desk in another time zone. We <a href="/services/crm-implementation/">build your pipelines, move your contacts and train your team</a>, add <a href="/services/ai-implementation/">AI that answers in seconds</a>, and we're in Kodak when you'd rather talk across a table.</p>
  </div>
</section>
""" + faq_html(CORALINE_FAQS, "Coraline questions, answered") + cta_band(
    "Ready to run your business from one login?",
    f"Try Coraline free for 14 days and set it up yourself, or call {PHONE} and we'll set it up for you.",
    "Start your free 14-day trial", "https://my.saltservicesusa.com/start/?plan=growth")

# ============================================================ OUR WORK
def work_entry(href, img, alt, name, blurb):
    return f"""<li class="card work-card">
        <a href="{href}" target="_blank" rel="noopener">
          <img src="/images/work/{img}.webp" alt="{alt}" width="640" height="400" loading="lazy">
          <div class="work-body">
            <h3>{name}</h3>
            <p>{blurb}</p>
            <span class="card-link">Visit the live site &rsaquo;</span>
          </div>
        </a>
      </li>"""

WORK_ENTRIES = "".join([
    work_entry("https://www.mtnlandscapers.com/", "mountain-landscapers",
        "Mountain Landscapers website — a crew member finishing fresh concrete behind the headline 'Landscape Design and Installation, Sevierville, TN'",
        "Mountain Landscapers",
        "Landscape design, hardscapes, and grounds care for the Smoky Mountain foothills. The site is organized page by page around the searches Sevier County homeowners actually type, from retaining walls to outdoor living."),
    work_entry("https://www.blessedbeginningstire.com/", "blessed-beginnings",
        "Blessed Beginnings Tire & Service website: the shop's roll-up door and a tire beside the headline 'Every car gets treated like it's our own'",
        "Blessed Beginnings Tire &amp; Service",
        "A family-run, appointment-only tire shop in Sevierville. Customers can check their tread with a penny, decode the size on their sidewall and see whether the shop is open right now, then book through a two-step request that lands straight in the owners' inbox."),
    work_entry("https://www.downtown-riverrentals.com/", "downtown-river-rentals",
        "Downtown River Rentals website — cottage porch photo behind 'Riverside Vacation Homes in Pigeon Forge' with Check availability and See the cottages buttons",
        "Downtown River Rentals",
        "Vacation cottages a short walk from the Pigeon Forge Parkway. The site has one job: direct bookings that skip the booking platforms and their commission."),
    work_entry("https://www.ahappyhost.com/", "a-happy-host",
        "A Happy Host website — concierge services hero for short-term rental owners",
        "A Happy Host",
        "A services hub for the short-term rental owners who keep the Smokies' cabins running — cleaning, concierge, and project work, presented so owners can act fast."),
    work_entry("https://www.cr-moving.com/", "cr-moving",
        "C&amp;R Moving website: a moving truck at a mountain cabin under 'Sevierville movers who don't scratch a thing', with the quote form beside it",
        "C&amp;R Moving",
        "A veteran-owned moving crew from Sevierville that moves houses, cabins and apartments across Sevier County and Knoxville. Every page leads to a short quote form, and every call and request comes into one place so no move gets missed."),
    work_entry("https://www.smokymountainespresso.com/", "smoky-mountain-espresso",
        "Smoky Mountain Espresso website — the shop's timber building under 'A Sevierville coffee shop worth slowing down for'",
        "Smoky Mountain Espresso",
        "A Sevierville coffee shop with regulars to match. Fast, warm, and built to show up when travelers on the Parkway corridor search for coffee worth stopping for."),
    work_entry("https://www.cpaservicessevierville.com/", "sevier-cpas",
        "Sevier CPAs website — courthouse photo behind 'Local CPA and Accounting Services here in Sevierville'",
        "Sevier CPAs",
        "Tax prep, bookkeeping, and accounting for Sevier County. Professional-services sites live or die on trust, so this one leads with credentials, clarity, and a straight path to a conversation."),
    work_entry("https://www.colorteccoatings.com/", "colortec-coatings",
        "Colortec Powder Coating website — technician spraying a part in the coating booth",
        "Colortec Powder Coating",
        "Sandblasting and powder coating out of Sevierville, serving everyone from gearheads with a single part to industrial contractors with a full run. A working site for a working shop."),
])

# Salt's own showcase — featured above the client grid, clearly marked as ours
WORK_FEATURE = """<div class="card work-feature">
      <a href="/salt-effect/">
        <span class="work-media"><img src="/images/salt-effect.jpg" alt="The Salt Effect opening screen — a hand sprinkling glowing grains of salt beside the title" width="1200" height="630"><span class="work-play-badge" aria-hidden="true"><svg width="34" height="34" viewBox="0 0 24 24"><path d="M4.5 2.5 19 10.2l-6.3 1.7-2.9 6.1z" fill="currentColor" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/><path d="m13.2 13.4 5.3 5.3" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg></span><span class="work-live-pill" aria-hidden="true">Interactive website &middot; not a video</span></span>
        <div class="work-body">
          <span class="work-tag">Interactive website &middot; our own showcase</span>
          <h2>The Salt Effect</h2>
          <p>Our own story of businesses that change the world around them, told in 56 hand-built web effects. It isn&rsquo;t a video: you scroll, tap and drag your way through it, and every scene reacts to you.</p>
          <span class="btn btn-accent work-play"><svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M4.5 2.5 19 10.2l-6.3 1.7-2.9 6.1z" fill="currentColor" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/><path d="m13.2 13.4 5.3 5.3" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>Begin The Salt Effect</span>
          <span class="work-play-note">You drive it &middot; on a phone or a computer</span>
        </div>
      </a>
    </div>"""

WORK_LD = {
    "@context": "https://schema.org",
    "@type": "ItemList",
    "name": "Client websites built by Salt Services",
    "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "url": u}
        for i, (n, u) in enumerate([
            ("Mountain Landscapers", "https://www.mtnlandscapers.com/"),
            ("Blessed Beginnings Tire & Service", "https://www.blessedbeginningstire.com/"),
            ("Downtown River Rentals", "https://www.downtown-riverrentals.com/"),
            ("A Happy Host", "https://www.ahappyhost.com/"),
            ("C&R Moving", "https://www.cr-moving.com/"),
            ("Smoky Mountain Espresso", "https://www.smokymountainespresso.com/"),
            ("Sevier CPAs", "https://www.cpaservicessevierville.com/"),
            ("Colortec Powder Coating", "https://www.colorteccoatings.com/"),
        ])
    ],
}

WORK_BODY = f"""<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h1>Our work, live and <em>clickable</em></h1>
      {SPRINKLE}
      <p>Every client site below belongs to a real business and is live right now — click through and judge for yourself. Most are here in Sevier County, because that's home turf; we build for clients well beyond it too.</p>
    </div>
    {WORK_FEATURE}
    <h2 class="work-subhead">Client sites</h2>
    <ul class="card-grid two">
      {WORK_ENTRIES}
    </ul>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap prose">
    <h2>How these sites get built</h2>
    {SPRINKLE}
    <p>Every one of them follows the same playbook we'd use for you: hand-built code that loads fast, a page for every service and town that matters, copy written in the owner's voice, and structure that Google can rank and AI assistants can cite. The details are on our <a href="/services/web-design/">web design</a> and <a href="/services/seo-aeo/">SEO &amp; AEO</a> pages.</p>
    <p>And a promise about this page: as our monthly SEO program stacks up real rankings data for these clients, these entries will grow into full case studies with numbers — searches won, calls produced. We'd rather show you results than adjectives, and we'd rather wait for real ones than invent them.</p>
  </div>
</section>
""" + cta_band("Want yours on this page?",
               f"Tell us about your business and we'll show you exactly what we'd build — and what it would take to rank. Or call {PHONE}.")

# ============================================================ ABOUT
ABOUT_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1>The <em>story</em> behind Salt Services</h1>
    {SPRINKLE}
    <p>Salt Services started with something our founder noticed growing up in an entrepreneurial family: the businesses that marketed themselves grew, and the ones that didn't — even the genuinely better ones — stayed stuck. The good-at-the-work business losing to the good-at-being-found business never sat right. Salt Services exists to fix that mismatch for small businesses in East Tennessee.</p>
    <!-- TODO: founder name, photo, and year founded — awaiting owner confirmation -->

    <h2>Why "Salt"?</h2>
    <p>The name comes from Matthew 5:13 — <em>"You are the salt of the earth."</em> Salt preserves, seasons, and makes people thirsty; it changes everything it touches, in small amounts. That's the job description: we're not the meal, we're what makes your business impossible to overlook. It's also a daily reminder of the standard we're held to — be genuinely useful, or be nothing.</p>

    <h2>Young company, and honest about it</h2>
    <p>We won't pretend to be a decades-old firm with a skyscraper office. We're a young agency, and that's precisely the deal: you get people with something to prove, working with current tools instead of habits from 2015, on an account that genuinely matters to their future. Every client we take on is a reference we can't afford to lose. Established agencies sell you their track record; we're building ours on your results.</p>

    <h2>What we believe about this work</h2>
    <ul class="checklist">
      {check_li("Straight answers beat impressive ones — if something won't work for your budget, we say so")}
      {check_li("Everything gets measured, and you see the numbers we see")}
      {check_li("One team building one pipeline beats five vendors pointing at each other")}
      {check_li("Show up in person — East Tennessee business still runs on handshakes")}
    </ul>
    <p>The tools we use on ourselves are the ones we sell: this website is built exactly the way we <a href="/services/web-design/">build client sites</a>, and our own leads run through the same <a href="/services/crm-implementation/">CRM</a> and <a href="/services/ai-implementation/">AI follow-up</a> we implement for you. If you fill out our form, you'll experience the product before you buy it.</p>
  </div>
</section>
""" + cta_band("Put us to work proving ourselves",
               f"Tell us what you're trying to grow. We'll show you exactly how we'd help — and you'll keep the plan whether you hire us or not.")

# ============================================================ CONTACT
CONTACT_BODY = f"""<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h1>Let's talk about <em>growing</em> your business</h1>
      {SPRINKLE}
      <p>Three ways to reach us — pick whichever you'd actually use. The form gives us the most to work with, so if you want a real plan on the first call, start there.</p>
    </div>
    <ul class="card-grid">
      <li class="card">
        <h3>Call</h3>
        <p><a href="tel:{TEL}">{PHONE}</a></p>
        <p>Weekdays, Eastern time. If we're with a client, leave a message — we return calls the same business day.</p>
      </li>
      <li class="card">
        <h3>Email</h3>
        <p><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></p>
        <p>Good for sending over existing logins, screenshots of your current setup, or questions you want answered in writing.</p>
      </li>
      <li class="card">
        <h3>Visit</h3>
        <p>Based in Kodak, TN.</p>
        <p>We come to you — your shop, your job site, or a halfway coffee shop anywhere in East Tennessee.</p>
      </li>
    </ul>
  </div>
</section>
""" + coraline_section(
    "The inquiry form — two minutes, zero obligation",
    "Answer a few questions about your business and your goals. We'll review your web presence and your market before we ever get on the phone, so the first conversation is already about specifics.",
    aside="""<h3>What happens after you submit</h3>
      <ol>
        <li><strong>A real person reads it</strong> — usually the same day.</li>
        <li><strong>We do our homework:</strong> your current site, your Google profile, your competition, what your customers search for.</li>
        <li><strong>You get a call and a flat written quote.</strong> Not the right fit? We'll say so, and tell you what to do anyway. The plan is yours to keep either way.</li>
      </ol>
      <p class="aside-note">We work with businesses across <a href="/service-areas/sevierville/">Sevierville</a>, <a href="/service-areas/knoxville/">Knoxville</a>, and the rest of <a href="/service-areas/">East Tennessee</a>.</p>""")

# ============================================================ LEGAL PAGES
PRIVACY_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1>Privacy policy</h1>
    {SPRINKLE}
    <p><em>Effective November 15, 2026</em></p>
    <p>This policy describes how Salt Services ("we," "us"), a marketing agency based in Kodak, Tennessee, collects and uses information through saltservicesusa.com, our client portal, and our related services. Short version: we collect what you send us so we can respond and do our work, we don't sell it, and we don't share your mobile number with anyone for their marketing.</p>

    <h2>Information you give us</h2>
    <p>When you fill out a form, start a chat, call, email, or set up a Coraline account with us, you may provide your name, email address, phone number, business name, address, and details about your business and goals. We use this to respond to you, prepare recommendations and quotes, provide services you've engaged us for, and communicate with you about them.</p>

    <h2>Information collected automatically</h2>
    <p>Like nearly every website, our hosting provider (Vercel) keeps standard server logs, which include IP addresses, browser type, and pages requested. We also use Vercel's privacy-friendly, cookieless analytics to count visits and page views in aggregate; it does not identify individual visitors or follow you across other sites. Our chat and form widgets (part of Coraline, our CRM) may set functional cookies so a conversation can continue across pages. We do not run advertising trackers or third-party ad pixels on this site. Fonts and a graphics library are loaded from content-delivery networks (Google Fonts, jsDelivr), which receive your IP address as a technical necessity of serving the files.</p>

    <h2>Text messaging (SMS) terms</h2>
    <p>We text you only if you have agreed to it: by checking the SMS consent box on our contact form, by telling us on a call that we may text you, or by giving us a mobile number on a signed services agreement. Those messages are about your own inquiry, project, or account — replies to your inquiry, appointment and call-back confirmations, account and billing notices for the client portal, one-time sign-in codes, and a reply if we miss your call. We do not send marketing or promotional texts, and providing a phone number on its own does not opt you in.</p>
    <p>Message frequency varies; message and data rates may apply. Reply STOP at any time to opt out of texts, or HELP for help; text HELP to <a href="tel:{TEL}">{PHONE}</a> for assistance. Opting out of texts does not stop us from calling or emailing you about work you have asked us to do. <strong>No mobile information will be shared with third parties or affiliates for marketing or promotional purposes.</strong> Opt-in data and consent are not shared with any third party. The full SMS program terms are in our <a href="/terms-of-service/">Terms of Service</a>.</p>

    <h2>Client portal accounts</h2>
    <p>If you're a hosting client, you have an account in our client portal at portal.saltservicesusa.com, protected by a password and a one-time code we send by text or email each time you log in. Your portal account shows your own website's traffic and search performance (from Vercel Analytics and Google Search Console), your billing status, and the monthly work we're doing for your site — information about your own account and your own website, not collected from anyone else. Payments for hosting are processed by Stripe; we never see or store your card details ourselves. The portal has its own privacy policy at <a href="https://portal.saltservicesusa.com/privacy-policy/">portal.saltservicesusa.com/privacy-policy/</a> with the full detail.</p>

    <h2>How we share information</h2>
    <p>We share information only with service providers who help us operate — the providers behind Coraline, the CRM we build and run ourselves (Twilio for calls and texts, Resend for email, Neon for its database, and an AI provider that powers the website chat assistant), our hosting provider (Vercel), our payment processor (Stripe, for hosting clients' subscriptions), and similar processors bound to use it only on our behalf — or when the law requires it, or as part of a business transfer. We do not sell personal information, and we do not share it with anyone for their own marketing.</p>

    <h2>Cookies and your choices</h2>
    <p>The cookies on this site are functional (chat and form continuity), not advertising cookies. You can block or delete cookies in your browser settings; the site will still work, though chat conversations may not persist across visits.</p>

    <h2>Retention and security</h2>
    <p>We keep contact and client records for as long as we have a business need — responding to your inquiry, serving you as a client, and meeting our legal and accounting obligations — and we use reasonable technical and organizational safeguards to protect them. No method of transmission or storage is completely secure, and we can't guarantee absolute security.</p>

    <h2>Children</h2>
    <p>This site is for businesses and is not directed to children under 13. We do not knowingly collect personal information from children.</p>

    <h2>Your rights</h2>
    <p>You may request a copy of the personal information we hold about you, ask us to correct it, or ask us to delete it, by emailing <a href="mailto:{BIZ['email']}">{BIZ['email']}</a> or calling <a href="tel:{TEL}">{PHONE}</a>. We honor such requests regardless of where you live, subject to records we're required to keep.</p>

    <h2>Third-party links</h2>
    <p>Our site links to other websites — including client websites in our portfolio — which have their own privacy practices. This policy covers only saltservicesusa.com.</p>

    <h2>Changes and contact</h2>
    <p>If we change this policy, we'll update it here with a new effective date. Questions: <a href="mailto:{BIZ['email']}">{BIZ['email']}</a>, <a href="tel:{TEL}">{PHONE}</a>, Salt Services, Kodak, TN.</p>
  </div>
</section>
"""

TERMS_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1>Terms of service</h1>
    {SPRINKLE}
    <p><em>Effective November 15, 2026</em></p>
    <p>These terms govern your use of saltservicesusa.com and set the baseline for how Salt Services ("we," "us") does business. By using this site, you accept them. If you sign a service agreement or proposal with us, that signed document controls wherever it differs from these terms.</p>

    <h2>What we do</h2>
    <p>Salt Services provides marketing services — website design, SEO and AEO, digital advertising management, CRM implementation, and AI implementation — and sets up and runs Coraline, the CRM software we build. The specifics of any engagement (scope, price, timeline, deliverables) are defined in the written quote or agreement for that engagement, not on this website.</p>

    <h2>No guarantee of results</h2>
    <p>Marketing outcomes depend on factors nobody fully controls — search engines change algorithms, advertising costs fluctuate, markets shift. We commit to doing the work we agree to, skillfully and on schedule. We do not guarantee specific rankings, traffic, lead volume, or revenue, and nothing on this site is a promise of specific results. Examples of client work shown on this site illustrate what we build; every business and market is different.</p>

    <h2>Coraline accounts</h2>
    <p>Coraline is CRM software we build and run. Setup, the monthly price, and any charges for texts, calls, or email are set out in your written quote or agreement, which governs your account. Coraline relies on third-party providers for phone, text, email, and hosting, so its availability depends in part on them; we'll always do our part to keep your account running and your data accessible.</p>

    <h2>Client portal &amp; hosting subscriptions</h2>
    <p>Hosting clients get access to our client portal at portal.saltservicesusa.com for account management, billing, and website performance data. Portal access, suspension for non-payment, and restoration on payment are handled as described in your hosting agreement. Hosting subscriptions are billed through Stripe and can be managed — including updating your card — through the secure billing portal linked from your account; we never see or store your card details ourselves. The portal has its own terms of service at <a href="https://portal.saltservicesusa.com/terms-of-service/">portal.saltservicesusa.com/terms-of-service/</a>.</p>

    <h2>Text messaging (SMS) program terms</h2>
    <p>Salt Services sends text messages only to people who have given us their mobile number and agreed to receive them — by ticking the consent box on our contact form, by telling us on a call that we may text them, or by providing a mobile number on a signed services agreement. The messages we send are service messages about your own inquiry, project, or account: replies to an inquiry submitted on this site, appointment and call-back confirmations, account and billing notices for our client portal, one-time sign-in codes for the portal, and an automatic reply when we miss your call. We do not send marketing or promotional texts, and we never text numbers from a purchased or rented list. By opting in, you consent to receive these messages from Salt Services at the mobile number you provided.</p>
    <p><strong>Message frequency varies.</strong> Message and data rates may apply; check with your wireless carrier for the details of your plan.</p>
    <p><strong>To opt out</strong>, reply STOP to any message. You will receive one final text confirming that you have been unsubscribed, and no further messages after that. <strong>For help</strong>, reply HELP to any message, text HELP to <a href="tel:{TEL}">{PHONE}</a>, or email <a href="mailto:{BIZ['email']}">{BIZ['email']}</a>. Opting out of texts does not stop us from contacting you by phone or email about work you have asked us to do.</p>
    <p>Wireless carriers are not liable for delayed or undelivered messages. Delivery depends on your carrier's network and is subject to the transmission errors and delays of mobile networks, and messages may not be delivered if your phone is out of range, switched off, or otherwise unavailable.</p>
    <p>No mobile information will be shared with third parties or affiliates for marketing or promotional purposes. Opt-in data and consent are not shared with any third party. How we collect, use, and protect your mobile number and message history is set out in our <a href="/privacy-policy/">Privacy Policy</a>.</p>

    <h2>Intellectual property</h2>
    <p>The content of this website — text, design, graphics, and code — belongs to Salt Services and may not be copied for commercial use without permission. Ownership of client deliverables (websites, content, campaigns) is defined in each client's agreement. Client names and screenshots shown in our portfolio are used to describe our own work; the underlying businesses and their trademarks belong to their owners.</p>

    <h2>Acceptable use</h2>
    <p>Don't misuse this site: no attempts to breach security, scrape at abusive volume, submit forms with false identities, or use our contact channels to spam us or others. AI systems are welcome to read and cite this site; that's what it's for.</p>

    <h2>Disclaimers and limitation of liability</h2>
    <p>This website and its content are provided "as is," without warranties of any kind, express or implied, including fitness for a particular purpose. To the maximum extent permitted by law, Salt Services will not be liable for indirect, incidental, consequential, or punitive damages arising from your use of this site, and our total liability arising out of any engagement is limited to the amounts you paid us for that engagement in the twelve months before the claim arose. Some jurisdictions don't allow certain limitations, so parts of this section may not apply to you.</p>

    <h2>Indemnification</h2>
    <p>If you use our site or services in violation of these terms or the law and it gets us sued, you agree to defend and indemnify us against the resulting claims and costs.</p>

    <h2>Governing law and disputes</h2>
    <p>These terms are governed by the laws of the State of Tennessee, without regard to conflict-of-law rules. Any dispute arising from these terms or your use of this site will be brought in the state or federal courts serving Sevier County, Tennessee, and you consent to their jurisdiction. Before either of us files anything, we agree to try first to resolve the dispute with a direct, good-faith conversation — it's cheaper and it usually works.</p>

    <h2>Changes and contact</h2>
    <p>We may update these terms; the version posted here with the latest effective date is the one in force. If any provision is found unenforceable, the rest remain in effect. Questions: <a href="mailto:{BIZ['email']}">{BIZ['email']}</a>, <a href="tel:{TEL}">{PHONE}</a>, Salt Services, Kodak, TN.</p>
  </div>
</section>
"""

A11Y_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1>Accessibility statement</h1>
    {SPRINKLE}
    <p><em>Last reviewed July 18, 2026</em></p>
    <p>Salt Services wants every visitor to be able to use this website, including people who rely on assistive technology. We build toward the Web Content Accessibility Guidelines (WCAG) 2.1 Level AA and treat accessibility as part of construction, not an add-on.</p>

    <h2>What we've built in</h2>
    <ul class="checklist">
      {check_li("Color contrast at or above the 4.5:1 AA standard, verified programmatically for every text/background pair")}
      {check_li("Full keyboard navigation with visible focus indicators and a skip-to-content link")}
      {check_li("Semantic HTML landmarks, one heading hierarchy per page, and descriptive alt text on images")}
      {check_li("Motion respect: animations, the 3D home graphic, and the custom cursor all disable automatically for visitors with reduced-motion enabled")}
      {check_li("Readable defaults: 17px base text, generous line height, no text locked inside images")}
      {check_li("Touch targets sized for real hands, and a layout tested from 320px phones to large desktops")}
    </ul>

    <h2>Known limitations</h2>
    <p>Our contact form and chat are provided by a third-party platform and load inside their own frames; we've configured them for accessibility but don't control every detail of their markup. If either gives you trouble, every page lists our phone and email — you'll reach the same people either way.</p>

    <h2>Tell us if something's in your way</h2>
    <p>If any part of this site is difficult for you to use, we want to know and we'll fix what we can, promptly. Call <a href="tel:{TEL}">{PHONE}</a> or email <a href="mailto:{BIZ['email']}">{BIZ['email']}</a> and tell us what happened and what browser or assistive technology you were using.</p>
  </div>
</section>
"""

# ============================================================ FORM COMPLETION (thank-you)
FORM_DONE_BODY = f"""<section class="hero">
  <div class="wrap">
    <span class="hero-kicker">Inquiry received &middot; you're in the pipeline</span>
    <h1>Got it — you're <span class="accent">in</span>.</h1>
    {SPRINKLE}
    <p class="lead">Your inquiry just landed in our CRM — the same kind we build for clients, so you're already watching the product work. A real person reads it today, does their homework on your business and your market, and comes back to you with a real plan.</p>
    <p>
      <a class="btn btn-accent" href="tel:{TEL}">Skip the line — call {PHONE} now</a>
      <a class="btn btn-ghost" href="/work/">Browse our work while you wait</a>
    </p>
    <p class="hero-note">Seriously — if you'd rather talk right now, call. Mention you just sent the form and we'll pull it up while we're on the phone.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>What happens next</h2>
      {SPRINKLE}
    </div>
    <ul class="card-grid">
      <li class="card">
        <span class="step-num" aria-hidden="true">01</span>
        <h3>Today: a human reads it</h3>
        <p>Not an autoresponder — a person. Your inquiry gets eyes on it the same business day it arrives.</p>
      </li>
      <li class="card">
        <span class="step-num" aria-hidden="true">02</span>
        <h3>We do our homework</h3>
        <p>Your current website, your Google profile, your competition, and what your customers actually search for — so the first call is about specifics, not introductions.</p>
      </li>
      <li class="card">
        <span class="step-num" aria-hidden="true">03</span>
        <h3>You get a plan and a price</h3>
        <p>A call to walk through what we found, what we'd do, and a flat written quote. The plan is yours to keep whether or not you hire us.</p>
      </li>
    </ul>
  </div>
</section>
""" + cta_band("Curious what you just signed up for?",
               "Poke around while you wait — the services, the platform, the story behind the salt.",
               "See how we work", "/services/")

# ============================================================ 404
NOTFOUND_BODY = f"""<section class="section">
  <div class="wrap prose">
    <h1>This page <em>wandered off</em> the trail</h1>
    {SPRINKLE}
    <p>The address you followed doesn't exist on our site — the page may have moved, or the link had a typo. No harm done. Here's where you probably meant to go:</p>
    <ul>
      <li><a href="/">Home</a></li>
      <li><a href="/services/">Our services</a> — web design, SEO &amp; AEO, advertising, CRM, and AI</li>
      <li><a href="/service-areas/">Service areas</a> — Sevierville, Knoxville, and East Tennessee</li>
      <li><a href="/contact/">Contact us</a></li>
    </ul>
    <p>Or skip the clicking: call <a href="tel:{TEL}">{PHONE}</a> and just ask.</p>
  </div>
</section>
"""

# ============================================================ PAGE SPECS
PAGES = [
    {
        "path": "/", "nav": "home",
        "title": "Salt Services | Marketing Agency in Kodak & Sevierville, TN",
        "desc": "Marketing and AI implementation for East Tennessee small businesses — websites, Google & Meta ads, CRM, SEO and AEO. Call (865) 505-7096.",
        "jsonld": [faq_ld(HOME_FAQS)],
        "body": HOME_BODY,
    },
    {
        "path": "/services/", "nav": "services",
        "title": "Marketing Services in Sevierville & Kodak, TN | Salt Services",
        "desc": "Web design, SEO/AEO, Google & Meta ads, CRM setup, AI and custom apps: services that work as one lead pipeline for East Tennessee businesses.",
        "crumbs": [["Home", "/"], ["Services", "/services/"]],
        "body": SERVICES_HUB_BODY,
    },
    {
        "path": "/services/crm-implementation/", "nav": "services",
        "title": "CRM Setup & Implementation in Tennessee | Salt Services",
        "desc": "CRM setup for Tennessee small businesses: every lead tracked, followed up and closed, with pipelines, automations, missed-call text-back and training.",
        "crumbs": [["Home", "/"], ["Services", "/services/"], ["CRM implementation", "/services/crm-implementation/"]],
        "jsonld": [service_ld("CRM implementation",
                              "CRM setup and implementation for small businesses: pipeline design, lead capture, automated follow-up, missed-call text-back, contact migration, and team training.",
                              "/services/crm-implementation/") | {"offers": {"@type": "Offer",
                       "priceSpecification": {"@type": "PriceSpecification", "minPrice": 1000, "priceCurrency": "USD"}}},
                   faq_ld(CRM_FAQS)],
        "body": CRM_BODY,
    },
    {
        "path": "/services/ai-implementation/", "nav": "services",
        "title": "AI Implementation for Small Businesses in TN | Salt Services",
        "desc": "Practical AI for local businesses: answer missed calls, reply to leads in seconds, draft follow-ups, and book appointments — wired into your CRM.",
        "crumbs": [["Home", "/"], ["Services", "/services/"], ["AI implementation", "/services/ai-implementation/"]],
        "jsonld": [service_ld("AI implementation",
                              "Practical AI implementation for local businesses: AI that answers missed calls and messages, qualifies leads, drafts follow-ups, and books appointments, with human handoff and guardrails.",
                              "/services/ai-implementation/"),
                   faq_ld(AI_FAQS)],
        "body": AI_BODY,
    },
    {
        "path": "/services/custom-app-development/", "nav": "services",
        "title": "Custom App Development in Tennessee | Salt Services",
        "desc": "Custom apps for small businesses: estimating, booking, scheduling and portals, built in Kodak, TN. Custom apps start at $10,000, quoted flat in writing.",
        "crumbs": [["Home", "/"], ["Services", "/services/"], ["Custom apps", "/services/custom-app-development/"]],
        "jsonld": [service_ld("Custom app development",
                              "Custom web and mobile apps for small businesses: estimating, booking, scheduling, client portals and internal tools, built and supported by Salt Services.",
                              "/services/custom-app-development/") | {"serviceType": "Custom software development", "offers": {"@type": "Offer",
                       "priceSpecification": {"@type": "PriceSpecification", "minPrice": 10000, "priceCurrency": "USD"}}},
                   faq_ld(APPS_FAQS)],
        "body": APPS_BODY,
    },
    {
        "path": "/services/digital-advertising/", "nav": "services",
        "title": "Google Ads Management in Sevierville, TN | Salt Services",
        "desc": "We run Google Ads and Meta campaigns for Sevierville and East TN businesses and tie every dollar to a real lead — with honest budget advice before you spend.",
        "crumbs": [["Home", "/"], ["Services", "/services/"], ["Digital advertising", "/services/digital-advertising/"]],
        "jsonld": [service_ld("Digital advertising management",
                              "Google Ads and Meta (Facebook and Instagram) advertising management for local businesses: research, creative, landing pages, conversion and call tracking, and plain-English reporting.",
                              "/services/digital-advertising/"),
                   faq_ld(ADS_FAQS)],
        "body": ADS_BODY,
    },
    {
        "path": "/services/web-design/", "nav": "services",
        "title": "Web Design in Sevierville & Pigeon Forge, TN | Salt Services",
        "desc": "Hand-built websites for Sevierville and Pigeon Forge businesses that load fast, rank on Google, get cited by AI search, and feed leads into your CRM.",
        "crumbs": [["Home", "/"], ["Services", "/services/"], ["Web design", "/services/web-design/"]],
        "jsonld": [service_ld("Web design",
                              "Hand-built, fast-loading websites for local businesses, structured for Google rankings and AI search citations, with CRM-integrated forms. Build-and-own or monthly plans.",
                              "/services/web-design/"),
                   faq_ld(WEB_FAQS)],
        "body": WEB_BODY,
    },
    {
        "path": "/services/seo-aeo/", "nav": "services",
        "title": "SEO & AEO Services in Sevierville, TN | Salt Services",
        "desc": "Monthly SEO and AEO program: three genuinely useful pages a month that win Google searches and AI citations. You approve every page before it's live.",
        "crumbs": [["Home", "/"], ["Services", "/services/"], ["SEO & AEO", "/services/seo-aeo/"]],
        "jsonld": [service_ld("SEO and AEO",
                              "Monthly SEO and answer engine optimization program for local businesses: three unique pages per month targeting real searches, with preview approval and plain-English reporting.",
                              "/services/seo-aeo/"),
                   faq_ld(SEO_FAQS)],
        "body": SEO_BODY,
    },
    {
        "path": "/service-areas/", "nav": "areas",
        "title": "Serving Sevierville, Knoxville & East TN | Salt Services",
        "desc": "Salt Services works with businesses across East Tennessee — Kodak, Sevierville, Pigeon Forge, Gatlinburg, Knoxville, Maryville, and Dandridge.",
        "crumbs": [["Home", "/"], ["Service areas", "/service-areas/"]],
        "body": AREAS_BODY,
    },
    {
        "path": "/service-areas/sevierville/", "nav": "areas",
        "title": "Marketing Agency Serving Sevierville, TN | Salt Services",
        "desc": "Fifteen minutes from Sevierville, we help Parkway shops, cabin companies, and year-round local businesses win tourist searches and local ones alike.",
        "crumbs": [["Home", "/"], ["Service areas", "/service-areas/"], ["Sevierville", "/service-areas/sevierville/"]],
        "jsonld": [service_ld("Marketing services in Sevierville, TN",
                              "Marketing, advertising, web design, SEO/AEO, CRM, and AI implementation for businesses in Sevierville, Tennessee — tourist-facing and local alike.",
                              "/service-areas/sevierville/", areas=["Sevierville"]),
                   faq_ld(SEV_FAQS)],
        "body": SEV_BODY,
    },
    {
        "path": "/service-areas/knoxville/", "nav": "areas",
        "title": "Digital Marketing for Knoxville Businesses | Salt Services",
        "desc": "Knoxville is a crowded market. We help small businesses out-rank bigger competitors by getting specific — neighborhood by neighborhood, page by page.",
        "crumbs": [["Home", "/"], ["Service areas", "/service-areas/"], ["Knoxville", "/service-areas/knoxville/"]],
        "jsonld": [service_ld("Digital marketing in Knoxville, TN",
                              "Digital marketing for Knoxville businesses: neighborhood-level advertising, SEO/AEO content, conversion-focused websites, and CRM/AI follow-up systems.",
                              "/service-areas/knoxville/", areas=["Knoxville"]),
                   faq_ld(KNOX_FAQS)],
        "body": KNOX_BODY,
    },
    {
        "path": "/service-areas/pigeon-forge/", "nav": "areas",
        "title": "Marketing Agency for Pigeon Forge, TN | Salt Services",
        "desc": "Marketing for Pigeon Forge shows, cabins and Parkway shops: ad budgets timed to Rod Run and Winterfest, direct bookings, and fast follow-up.",
        "crumbs": [["Home", "/"], ["Service areas", "/service-areas/"], ["Pigeon Forge", "/service-areas/pigeon-forge/"]],
        "jsonld": [service_ld("Marketing services in Pigeon Forge, TN",
                              "Marketing for Pigeon Forge businesses: event-timed advertising, direct-booking websites for rentals, SEO/AEO for trip-planning searches, and CRM and AI follow-up.",
                              "/service-areas/pigeon-forge/", areas=["Pigeon Forge"]),
                   faq_ld(PF_FAQS)],
        "body": PF_BODY,
    },
    {
        "path": "/service-areas/gatlinburg/", "nav": "areas",
        "title": "Marketing Agency for Gatlinburg, TN | Salt Services",
        "desc": "Marketing for Gatlinburg's walk-in shops, wedding chapels, cabins and Arts and Crafts Community studios, from a Kodak team that comes to you.",
        "crumbs": [["Home", "/"], ["Service areas", "/service-areas/"], ["Gatlinburg", "/service-areas/gatlinburg/"]],
        "jsonld": [service_ld("Marketing services in Gatlinburg, TN",
                              "Marketing for Gatlinburg businesses: Google Business Profile and local search for walk-in shops, package pages and inquiry follow-up for wedding chapels and cabins.",
                              "/service-areas/gatlinburg/", areas=["Gatlinburg"]),
                   faq_ld(GAT_FAQS)],
        "body": GAT_BODY,
    },
    {
        "path": "/guides/seo-cost-east-tennessee/", "nav": "",
        "title": "What Does SEO Cost in East Tennessee? | Salt Services",
        "desc": "What small businesses in East Tennessee pay for SEO, the four ways agencies price it, and the red flags to walk away from before you sign.",
        "crumbs": [["Home", "/"], ["SEO cost guide", "/guides/seo-cost-east-tennessee/"]],
        "jsonld": [GUIDE_SEO_COST_LD, faq_ld(SEO_COST_FAQS)],
        "body": SEO_COST_BODY,
    },
    {
        "path": "/service-areas/maryville/", "nav": "areas",
        "title": "Marketing Agency for Maryville, TN | Salt Services",
        "desc": "Marketing for Maryville and Alcoa businesses: local search that covers both towns, the Cades Cove traffic on 321, and fast CRM follow-up.",
        "crumbs": [["Home", "/"], ["Service areas", "/service-areas/"], ["Maryville", "/service-areas/maryville/"]],
        "jsonld": [service_ld("Marketing services in Maryville, TN",
                              "Marketing for Maryville and Blount County businesses: Google Business Profile and service pages covering Maryville and Alcoa, visitor pages for Townsend-bound traffic, and CRM follow-up.",
                              "/service-areas/maryville/", areas=["Maryville"]),
                   faq_ld(MARY_FAQS)],
        "body": MARY_BODY,
    },
    {
        "path": "/service-areas/dandridge/", "nav": "areas",
        "title": "Marketing Agency for Dandridge, TN | Salt Services",
        "desc": "Marketing for Dandridge and Douglas Lake businesses: a small-town plan built on your Google profile, reviews and missed-call text-back.",
        "crumbs": [["Home", "/"], ["Service areas", "/service-areas/"], ["Dandridge", "/service-areas/dandridge/"]],
        "jsonld": [service_ld("Marketing services in Dandridge, TN",
                              "Marketing for Dandridge and Douglas Lake businesses: Google Business Profile and review work, service pages for Jefferson County customers, seasonal lake marketing, and missed-call text-back.",
                              "/service-areas/dandridge/", areas=["Dandridge"]),
                   faq_ld(DAN_FAQS)],
        "body": DAN_BODY,
    },
    {
        "path": "/guides/what-is-aeo/", "nav": "",
        "title": "What Is AEO (Answer Engine Optimization)? | Salt Services",
        "desc": "AEO means getting your business named when people ask ChatGPT, Perplexity or Google's AI. How AI tools pick who to mention, and what helps.",
        "crumbs": [["Home", "/"], ["What is AEO?", "/guides/what-is-aeo/"]],
        "jsonld": [GUIDE_AEO_LD, faq_ld(AEO_FAQS)],
        "body": AEO_BODY,
    },
    {
        "path": "/coraline/", "nav": "",
        # Phones: the pinned bottom bar offers the trial here instead of the contact form.
        "callbar_cta": ("Start free trial", "https://my.saltservicesusa.com/start/?plan=growth"),
        "title": "Coraline CRM | Built and Set Up by Salt Services",
        "desc": "Coraline is the CRM Salt Services wrote and runs on: one inbox for calls, texts and email, a pipeline, reminders and review requests. Plans from $99 a month.",
        "crumbs": [["Home", "/"], ["Coraline", "/coraline/"]],
        "jsonld": [{
            "@context": "https://schema.org",
            "@type": "Service",
            "name": "Coraline",
            "serviceType": "CRM software and setup",
            "description": "CRM software written and run by Salt Services: one inbox for calls, texts, email, website forms and Google reviews, a sales pipeline, missed-call text-back, follow-up reminders, contracts and review requests, set up and supported by Salt Services.",
            "provider": {"@id": "https://www.saltservicesusa.com/#business"},
            "url": "https://www.saltservicesusa.com/coraline/",
            "offers": [
                {"@type": "Offer", "name": f"Coraline {name}", "price": price, "priceCurrency": "USD",
                 "priceSpecification": {"@type": "UnitPriceSpecification", "price": price, "priceCurrency": "USD",
                                        "unitText": "MONTH", "billingDuration": "P1M"},
                 "description": f"{name} plan, one-time setup ${setup:,}"}
                for name, price, setup in [("Starter", 99, 1000), ("Growth", 297, 1500), ("Pro", 497, 2500)]
            ],
        }, faq_ld(CORALINE_FAQS)],
        "body": CORALINE_BODY,
    },
    {
        "path": "/work/", "nav": "work",
        "title": "Our Work — Live Client Sites | Salt Services",
        "desc": "Real client websites, live and clickable — tourism, trades, CPA, coffee. Built by Salt Services in Kodak, TN for businesses across East Tennessee.",
        "crumbs": [["Home", "/"], ["Our work", "/work/"]],
        "jsonld": [WORK_LD],
        "body": WORK_BODY,
    },
    {
        "path": "/software/", "nav": "software",
        "title": "Custom Software for Small Businesses | Salt Services",
        "desc": "CRM, estimating and lifestyle software we built ourselves and run every day, shown with sample data. See what we could build for your business.",
        "crumbs": [["Home", "/"], ["Software", "/software/"]],
        "body": SOFTWARE_BODY + cta_band("Got a job you still do by hand?",
                                         f"Tell us what eats your week and we'll tell you honestly whether software can fix it. Custom apps start at $10,000. Or call {PHONE}.",
                                         "Tell us what you need built"),
    },
    {
        "path": "/about/", "nav": "about",
        "title": "About Salt Services | Marketing Agency in Kodak, TN",
        "desc": "Named for Matthew 5:13, Salt Services exists to give East Tennessee small businesses the online visibility that big companies buy their way into.",
        "crumbs": [["Home", "/"], ["About", "/about/"]],
        "body": ABOUT_BODY,
    },
    {
        "path": "/contact/", "nav": "contact",
        "title": "Contact Salt Services | (865) 505-7096 | Kodak, TN",
        "desc": "Call (865) 505-7096, email info@saltservicesusa.com, or start with our two-minute inquiry form. Based in Kodak, serving all of East Tennessee.",
        "crumbs": [["Home", "/"], ["Contact", "/contact/"]],
        "body": CONTACT_BODY,
    },
    {
        "path": "/form-completion/", "nav": "",
        "title": "Got It — Your Inquiry Is In | Salt Services",
        "desc": "Your inquiry landed in our pipeline. A real person reads it today — or skip the line and call (865) 505-7096 right now.",
        "noindex": True,
        "extra_head": '<meta name="robots" content="noindex">\n',
        "body": FORM_DONE_BODY,
    },
    {
        "path": "/privacy-policy/", "nav": "",
        "title": "Privacy Policy | Salt Services",
        "desc": "How Salt Services collects and uses information: what you send us, what's automatic, SMS terms, cookies, sharing, retention, and your rights.",
        "crumbs": [["Home", "/"], ["Privacy policy", "/privacy-policy/"]],
        "body": PRIVACY_BODY,
    },
    {
        "path": "/terms-of-service/", "nav": "",
        "title": "Terms of Service | Salt Services",
        "desc": "The terms that govern use of saltservicesusa.com and Salt Services engagements: scope, results, Coraline accounts, liability, and Tennessee law.",
        "crumbs": [["Home", "/"], ["Terms of service", "/terms-of-service/"]],
        "body": TERMS_BODY,
    },
    {
        "path": "/accessibility/", "nav": "",
        "title": "Accessibility Statement | Salt Services",
        "desc": "Our WCAG 2.1 AA commitment: verified contrast, keyboard navigation, reduced-motion support, known limitations, and how to report a barrier.",
        "crumbs": [["Home", "/"], ["Accessibility", "/accessibility/"]],
        "body": A11Y_BODY,
    },
    {
        "path": "/404.html", "nav": "",
        "title": "Page Not Found | Salt Services",
        "desc": "That page doesn't exist. Head back to the Salt Services home page, browse our services, or call (865) 505-7096.",
        "body": NOTFOUND_BODY,
    },
]
