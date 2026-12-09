#!/usr/bin/env python3
"""Generator for the Northline Demo Studio site.

One shared template -> 4 pages, in two versions:
  build/before/  - no Tiny Ant code
  build/after/   - the same site with the Tiny Ant line in <head>
"""
import os, shutil, sys

TINY_ANT_LINE = '<script src="https://app.tinyant.io/v.js" data-ws="yrtbrmmdta5ks5v6" defer></script>'

# ---- this comment marks the exact place where the Tiny Ant line goes -------
HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex, nofollow">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="stylesheet" href="style.css">

  <!-- Tiny Ant: paste the one line from Settings here -->
{tiny_ant}
</head>
<body>
<header class="site-head">
  <div class="wrap head-inner">
    <a class="brand" href="index.html">Northline<span>Demo Studio</span></a>
    <nav class="nav">
      <a href="index.html"{a_home}>Home</a>
      <a href="services.html"{a_services}>Services</a>
      <a href="pricing.html"{a_pricing}>Pricing</a>
      <a href="privacy.html"{a_privacy}>Privacy</a>
    </nav>
  </div>
</header>
<main>
"""

FOOT = """</main>
<footer class="site-foot">
  <div class="wrap foot-inner">
    <p class="demo-note">Demo website for a Tiny Ant tutorial.</p>
    <nav class="foot-nav">
      <a href="index.html">Home</a>
      <a href="services.html">Services</a>
      <a href="pricing.html">Pricing</a>
      <a href="privacy.html">Privacy</a>
    </nav>
  </div>
</footer>
</body>
</html>
"""

HOME = """
  <section class="hero">
    <div class="wrap">
      <p class="eyebrow">B2B studio &middot; Tallinn</p>
      <h1>Websites and brand identity for growing businesses</h1>
      <p class="lede">Northline is a small studio. We design, build and look after websites
        that make a company easy to understand and easy to trust.</p>
      <p class="cta-row">
        <a class="btn btn-primary" href="services.html">View services</a>
        <a class="btn btn-ghost" href="pricing.html">See pricing</a>
      </p>
    </div>
  </section>

  <section class="band">
    <div class="wrap">
      <h2>What we are good at</h2>
      <div class="cards">
        <article class="card">
          <h3>Clear structure</h3>
          <p>We start with the questions your buyers actually ask, then build the pages around them.</p>
        </article>
        <article class="card">
          <h3>Design that lasts</h3>
          <p>A calm visual system with one accent colour, generous spacing and type that reads well on any screen.</p>
        </article>
        <article class="card">
          <h3>Steady support</h3>
          <p>After launch we keep the site fast, current and easy for your team to edit.</p>
        </article>
      </div>
    </div>
  </section>

  <section class="strip">
    <div class="wrap strip-inner">
      <h2>Ready to look at the details?</h2>
      <p class="cta-row">
        <a class="btn btn-primary" href="services.html">View services</a>
        <a class="btn btn-ghost" href="pricing.html">See pricing</a>
      </p>
    </div>
  </section>
"""

SERVICES = """
  <section class="page-head">
    <div class="wrap">
      <p class="eyebrow">Services</p>
      <h1>Three ways we work with you</h1>
      <p class="lede">Most projects start with one of these and grow from there.</p>
    </div>
  </section>

  <section class="band">
    <div class="wrap">
      <div class="cards">
        <article class="card">
          <h3>Website design</h3>
          <p>A small, well-structured site that explains what you do and brings in enquiries.</p>
          <ul>
            <li>Structure and page plan</li>
            <li>Design and build</li>
            <li>Copy review before launch</li>
          </ul>
        </article>
        <article class="card">
          <h3>Brand identity</h3>
          <p>A simple, usable identity your team can apply without a designer in the room.</p>
          <ul>
            <li>Logo and colour system</li>
            <li>Type and layout rules</li>
            <li>Short brand guide</li>
          </ul>
        </article>
        <article class="card">
          <h3>Ongoing support</h3>
          <p>Steady care after launch, so the site keeps working while you run the business.</p>
          <ul>
            <li>Updates and small changes</li>
            <li>Speed and uptime checks</li>
            <li>Monthly report</li>
          </ul>
        </article>
      </div>
    </div>
  </section>

  <section class="strip">
    <div class="wrap strip-inner">
      <h2>Want to see what this costs?</h2>
      <p class="cta-row">
        <a class="btn btn-primary" href="pricing.html">See pricing</a>
        <a class="btn btn-ghost" href="index.html">Back to home</a>
      </p>
    </div>
  </section>
"""

PRICING = """
  <section class="page-head">
    <div class="wrap">
      <p class="eyebrow">Pricing</p>
      <h1>Three illustrative ways to work together</h1>
      <p class="lede">The options and figures on this page are for demonstration only.
        They are not a real offer.</p>
    </div>
  </section>

  <section class="band">
    <div class="wrap">
      <div class="cards">
        <article class="card price">
          <h3>Starter site</h3>
          <p class="amount">&euro;2,400 <span>one-off</span></p>
          <p>A three to five page site for a company that needs a clear first presence.</p>
          <ul>
            <li>Structure and design</li>
            <li>Build and launch</li>
            <li>Two rounds of changes</li>
          </ul>
        </article>
        <article class="card price featured">
          <h3>Brand package</h3>
          <p class="amount">&euro;4,900 <span>one-off</span></p>
          <p>Identity and website together, so everything speaks with one voice.</p>
          <ul>
            <li>Logo and colour system</li>
            <li>Short brand guide</li>
            <li>Website design and build</li>
          </ul>
        </article>
        <article class="card price">
          <h3>Support retainer</h3>
          <p class="amount">&euro;390 <span>per month</span></p>
          <p>For teams that want the site cared for without hiring in-house.</p>
          <ul>
            <li>Monthly updates</li>
            <li>Speed and uptime checks</li>
            <li>Priority replies</li>
          </ul>
        </article>
      </div>
      <p class="fineprint">Demonstration figures. Nothing on this page can be bought.</p>
    </div>
  </section>

  <section class="strip">
    <div class="wrap strip-inner">
      <h2>Have a look at the services again</h2>
      <p class="cta-row">
        <a class="btn btn-primary" href="services.html">View services</a>
        <a class="btn btn-ghost" href="index.html">Back to home</a>
      </p>
    </div>
  </section>
"""

PRIVACY = """
  <section class="page-head">
    <div class="wrap">
      <p class="eyebrow">Privacy</p>
      <h1>Privacy notice</h1>
      <p class="lede">This is a demonstration website built for a Tiny Ant tutorial video.
        It sells nothing, has no forms and collects no contact details.</p>
    </div>
  </section>

  <section class="band narrow">
    <div class="wrap prose">
      <h2>Website visitor analytics</h2>
      <p>We use Tiny Ant, provided by Growthland O&Uuml; in Estonia, to understand which
        organisations may be visiting this website. The service records pages viewed, the
        referring website, time, device category and network information, including its country
        and city. Where available, it adds company information.</p>
      <p>The IP address is processed to identify the network and group page views using a code
        that changes daily. It is not stored as such: a salted one-way hash of the address is
        kept for up to 30 days to reuse company lookups. Tiny Ant Visitors does not set cookies
        or store information in your browser. Visit records are kept for 90 days and cached
        company lookups for 30 days.</p>

      <h2>What this means in practice</h2>
      <p>The service reports organisations, not individuals. A company match comes from the
        network a visit arrives through, so it is an indication rather than proof of anyone's
        employer, and it says nothing about who visited or what they intend to do. Many visits
        from home and mobile connections cannot be matched to an organisation at all, and the
        location shown refers to the network rather than the visitor's real position.</p>

      <h2>Legal basis</h2>
      <p>A real website operator sets out its own legal basis for this processing, normally
        legitimate interest in understanding business demand, and checks whether consent is
        required in its country. Cookie-free tracking does not automatically settle every
        privacy or consent question.</p>
      <p>This page belongs to a demonstration site. No business interest is pursued here and no
        visitor data is used for sales.</p>

      <h2>Contact</h2>
      <p>Northline Demo Studio is a fictional company created for a tutorial recording. For
        anything about Tiny Ant Visitors itself, see tinyant.io.</p>
    </div>
  </section>
"""

PAGES = [
    ("index.html", "", "Northline Demo Studio &mdash; websites and brand identity",
     "Demo website built for a Tiny Ant tutorial.", HOME, "home"),
    ("services.html", "", "Services &mdash; Northline Demo Studio",
     "Website design, brand identity and ongoing support.", SERVICES, "services"),
    ("pricing.html", "", "Pricing &mdash; Northline Demo Studio",
     "Three illustrative ways to work together. Demonstration figures only.", PRICING, "pricing"),
    ("privacy.html", "", "Privacy &mdash; Northline Demo Studio",
     "How this demonstration website uses Tiny Ant Visitors.", PRIVACY, "privacy"),
]

CSS = open(os.path.join(os.path.dirname(__file__), "style.css")).read()
ROBOTS = "User-agent: *\nDisallow: /\n"


def build(outdir, with_tiny_ant):
    if os.path.isdir(outdir):
        shutil.rmtree(outdir)
    tiny = ("  " + TINY_ANT_LINE + "\n") if with_tiny_ant else ""
    for path, root, title, desc, body, active in PAGES:
        full = os.path.join(outdir, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        flags = {("a_" + k): (' class="is-active"' if k == active else "")
                 for k in ("home", "services", "pricing", "privacy")}
        html = (HEAD.format(title=title, desc=desc, root=root, tiny_ant=tiny, **flags)
                + body.format(root=root)
                + FOOT.format(root=root))
        with open(full, "w") as f:
            f.write(html)
    with open(os.path.join(outdir, "style.css"), "w") as f:
        f.write(CSS)
    with open(os.path.join(outdir, "robots.txt"), "w") as f:
        f.write(ROBOTS)
    with open(os.path.join(outdir, ".nojekyll"), "w") as f:
        f.write("")
    print("built", outdir, "(tiny ant: %s)" % ("yes" if with_tiny_ant else "no"))


if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else "build"
    build(os.path.join(base, "before"), False)
    build(os.path.join(base, "after"), True)
