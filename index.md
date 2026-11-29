---
layout: home
title: "Home"
---

<section class="hero">
  <div class="hero-inner">
    <span class="hero-eyebrow">Data Science · Quantitative Finance · Visualisation</span>
    <h1 class="hero-title">Scientific Modelling, Quantitative Finance &amp; Data Visualisation</h1>
    <p class="hero-lead">
      A portfolio of reproducible Python and R analyses—spanning market backtests, personal finance simulations, computational biology models, and data visualisation workshops by <strong>Darren Teo</strong>.
    </p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="{{ '/DS_finance/' | relative_url }}">Explore Data Science · Finance</a>
      <a class="btn btn-secondary" href="{{ '/DS_files/' | relative_url }}">Bio &amp; Scientific Modelling</a>
      <a class="btn btn-secondary" href="{{ '/sps_workshops/' | relative_url }}">R &amp; Python Workshops</a>
    </div>
  </div>
</section>

<section class="home-section">
  <div class="section-header">
    <h2>Collections</h2>
    <p>Four focused tracks covering quantitative finance studies, scientific modelling, and Python/R visualisation curricula.</p>
  </div>
  <div class="collections-grid">
    {% for section in site.data.navigation %}
    <a class="collection-card {% if section.highlight %}is-highlight{% endif %}" href="{{ section.url | relative_url }}">
      <div class="collection-top">
        <span class="badge {% if section.highlight %}is-finance{% endif %}">{{ section.badge }}</span>
        <span class="collection-count">{{ section.items | size }} {% if section.items.size == 1 %}topic{% else %}topics{% endif %}</span>
      </div>
      <h3>{{ section.title }}{% if section.tag %} · {{ section.tag }}{% endif %}</h3>
      <p>{{ section.description }}</p>
      <span class="card-cta">Open collection &rarr;</span>
    </a>
    {% endfor %}
  </div>
</section>

<section class="home-section">
  <div class="section-header">
    <h2>Featured Projects &amp; Studies</h2>
    <p>Short, focused case studies with reproducible code toggles and interactive charts.</p>
  </div>
  <div class="featured-grid">
    <a class="featured-card" href="{{ '/DS_finance/sp500_top_n_backtest.html' | relative_url }}">
      <div class="featured-thumb">
        <img src="{{ '/assets/images/reddit_analysis/equity_curves_combined.png' | relative_url }}" alt="S&amp;P 500 Top-N Winner-Picking Backtest equity curves" loading="lazy">
      </div>
      <div class="featured-body">
        <span class="featured-tag">Data Science · Finance</span>
        <h3>S&amp;P 500 Top-N Backtest (1990–2024)</h3>
        <p>35-year point-in-time Top 1–4 rotation vs. S&amp;P 500 Total Return, drawdowns, and Singapore dividend WHT drag.</p>
      </div>
    </a>

    <a class="featured-card" href="{{ '/DS_finance/lump_sum_vs_dca_part1.html' | relative_url }}">
      <div class="featured-thumb">
        <img src="{{ '/assets/images/lump_sum_vs_dca/fig1_win_rate_heatmaps.png' | relative_url }}" alt="Lump Sum vs. DCA win-rate heatmaps across cash-yield regimes" loading="lazy">
      </div>
      <div class="featured-body">
        <span class="featured-tag">Data Science · Finance</span>
        <h3>Lump Sum vs. Dollar-Cost Averaging</h3>
        <p>Rolling 34-year VTSMX &amp; T-bill backtest comparing win rates, scale-invariant wealth drag, and crash cushions.</p>
      </div>
    </a>

    <a class="featured-card" href="{{ '/DS_finance/market_crashing_part1.html' | relative_url }}">
      <div class="featured-thumb">
        <img src="{{ '/assets/images/market_crash_survival/fig2_return_distribution_funnel.png' | relative_url }}" alt="SPY 1-year return distribution and 20-year volatility funnel" loading="lazy">
      </div>
      <div class="featured-body">
        <span class="featured-tag">Data Science · Finance</span>
        <h3>Market Is Crashing?! What To Do</h3>
        <p>34-year SPY rolling volatility funnel, post-10% ATH rebounds, and 2026 VWRA/VT reality check.</p>
      </div>
    </a>

    <a class="featured-card" href="{{ '/DS_finance/intrayear_drawdowns.html' | relative_url }}">
      <div class="featured-thumb">
        <img src="{{ '/assets/images/reddit_analysis/fig3_pain_vs_gain.png' | relative_url }}" alt="Pain vs Gain scatter showing 65.4% fake-out rate across 7 ETFs" loading="lazy">
      </div>
      <div class="featured-body">
        <span class="featured-tag">Data Science · Finance</span>
        <h3>Intra-Year Drawdowns &amp; 65% Fake-Outs</h3>
        <p>174 calendar ticker-years across SPY, QQQ, IWM, EFA, EEM, GLD, and VT comparing peak timing vs. DCA.</p>
      </div>
    </a>

    <a class="featured-card" href="{{ '/DS_finance/investing_math_part1.html' | relative_url }}">
      <div class="featured-thumb">
        <img src="{{ '/assets/images/investments_wont_make_you_rich/shovel_vs_return.png' | relative_url }}" alt="Savings rate versus rate of return simulation" loading="lazy">
      </div>
      <div class="featured-body">
        <span class="featured-tag">Data Science · Finance</span>
        <h3>Why Index Funds Won't Make You Rich</h3>
        <p>Savings rate dominance, $1M inflation erosion, and 10,000-path Monte Carlo volatility drag.</p>
      </div>
    </a>

    <a class="featured-card" href="{{ '/DS_finance/dca_vs_market_timing.html' | relative_url }}">
      <div class="featured-thumb">
        <img src="{{ '/assets/images/timing_vs_dca/06_dca_vs_timing_winrates.png' | relative_url }}" alt="DCA Only vs 5 Market Timers win-rate heatmap across 46 years of VFINX" loading="lazy">
      </div>
      <div class="featured-body">
        <span class="featured-tag">Data Science · Finance</span>
        <h3>Can You Beat a Time Traveller? Just DCA vs. Market Timers</h3>
        <p>36 years of unadjusted VFINX + real dividend payouts pitting Just DCA against no-foresight dip buyers, 80/20 warchests, and peak starts.</p>
      </div>
    </a>

    <a class="featured-card" href="{{ '/DS_files/autoencoders.html' | relative_url }}">
      <div class="featured-thumb">
        <img src="{{ '/DS_files/autoencoder_figs/GSE100866.png' | relative_url }}" alt="UMAP clustering of CBMC scRNA-seq data" loading="lazy">
      </div>
      <div class="featured-body">
        <span class="featured-tag">Data Science · Bio &amp; ML</span>
        <h3>Autoencoders for Single-Cell Transcriptomes</h3>
        <p>TensorFlow bottleneck dimensionality reduction and UMAP clustering on GSE100866 cord blood mononuclear cells.</p>
      </div>
    </a>
  </div>
</section>
