---
layout: home
title: "Home"
---

<section class="hero">
  <div class="hero-inner">
    <span class="hero-eyebrow">NUS Life Sciences · Special Programme in Science</span>
    <h1 class="hero-title">Scientific Modelling, Computational Biology &amp; Data Visualisation</h1>
    <p class="hero-lead">
      A curated archive of Python and R projects, epidemiological and ecological models, single-cell deep learning experiments, and hands-on data visualisation workshops by <strong>Darren Teo</strong>.
    </p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="{{ '/DS_files/' | relative_url }}">Explore Data Science Projects</a>
      <a class="btn btn-secondary" href="{{ '/sps_workshops/' | relative_url }}">Browse R &amp; Python Workshops</a>
    </div>
  </div>
</section>

<section class="home-section">
  <div class="section-header">
    <h2>Collections</h2>
    <p>Four structured tracks covering scientific modelling, visualisation curricula, and undergraduate research notes.</p>
  </div>
  <div class="collections-grid">
    {% for section in site.data.navigation %}
    <a class="collection-card" href="{{ section.url | relative_url }}">
      <div class="collection-top">
        <span class="badge">{{ section.badge }}</span>
        <span class="collection-count">{{ section.items | size }} {% if section.items.size == 1 %}topic{% else %}topics{% endif %}</span>
      </div>
      <h3>{{ section.title }}</h3>
      <p>{{ section.description }}</p>
      <span class="card-cta">Open collection &rarr;</span>
    </a>
    {% endfor %}
  </div>
</section>

<section class="home-section">
  <div class="section-header">
    <h2>Featured Projects &amp; Guides</h2>
    <p>Jump straight into popular notebooks, statistical analyses, and interactive flowcharts.</p>
  </div>
  <div class="featured-grid">
    <a class="featured-card" href="{{ '/DS_files/reddit_analysis.html' | relative_url }}">
      <div class="featured-thumb">
        <img src="{{ '/assets/images/reddit_analysis/fig3_pain_vs_gain.png' | relative_url }}" alt="Pain vs Gain scatterplot of intra-year ETF drawdowns and full-year returns" loading="lazy">
      </div>
      <div class="featured-body">
        <span class="featured-tag">Quantitative Finance · Python</span>
        <h3>Intra-Year Drawdowns &amp; Market Fake-Outs</h3>
        <p>Empirical study across 7 ETFs (1993–2025) reproducing drawdown fake-out rates, Monthly DCA resilience, and multi-year recovery.</p>
      </div>
    </a>

    <a class="featured-card" href="{{ '/DS_files/autoencoders.html' | relative_url }}">
      <div class="featured-thumb">
        <img src="{{ '/DS_files/autoencoder_figs/GSE100866.png' | relative_url }}" alt="UMAP clustering of CBMC scRNA-seq data" loading="lazy">
      </div>
      <div class="featured-body">
        <span class="featured-tag">Deep Learning · scRNA-seq</span>
        <h3>Autoencoders for Single-Cell Transcriptomes</h3>
        <p>TensorFlow bottleneck dimensionality reduction and UMAP clustering on GSE100866 cord blood mononuclear cells.</p>
      </div>
    </a>

    <a class="featured-card" href="{{ '/DS_files/Covid_SIR_Model_with_Restrictions.html' | relative_url }}">
      <div class="featured-thumb">
        <img src="{{ '/assets/images/Covid%20with%20Mask/output_5_0.png' | relative_url }}" alt="SIR epidemic model with mask wearing" loading="lazy">
      </div>
      <div class="featured-body">
        <span class="featured-tag">Epidemiology · Python</span>
        <h3>COVID-19 SIR Model with Mask Wearing</h3>
        <p>Coupled differential equation simulations exploring how transmission reduction flattens epidemic curves.</p>
      </div>
    </a>

    <a class="featured-card" href="{{ '/DS_files/CO2_Tides.html' | relative_url }}">
      <div class="featured-thumb">
        <img src="{{ '/assets/images/CO2Tides/CO2VSHumid.png' | relative_url }}" alt="CO2 levels vs humidity by tide level" loading="lazy">
      </div>
      <div class="featured-body">
        <span class="featured-tag">Field Ecology · R</span>
        <h3>CO₂ vs Tide Levels at Labrador Park</h3>
        <p>ANCOVA modelling and VIF diagnostics on Raspberry Pi sensor measurements along Singapore's coastal trail.</p>
      </div>
    </a>

    <a class="featured-card" href="{{ '/tfi_files/apply_covid/Application_Covid_Misrep.html' | relative_url }}">
      <div class="featured-thumb">
        <img src="{{ '/assets/images/tfi/apply%20covid/Misrepp/output_3_0.png' | relative_url }}" alt="Corrected dual-axis COVID-19 plot" loading="lazy">
      </div>
      <div class="featured-body">
        <span class="featured-tag">Data Literacy · Python</span>
        <h3>Spotting &amp; Fixing Misleading COVID-19 Charts</h3>
        <p>Recreating and correcting real-world dual-axis and unsorted-date chart misrepresentations in Matplotlib.</p>
      </div>
    </a>

    <a class="featured-card" href="{{ '/DS_files/reddit_analysis.html' | relative_url }}">
      <div class="featured-thumb">
        <img src="{{ '/assets/images/reddit_analysis/equity_curves_combined.png' | relative_url }}" alt="S&amp;P 500 Top-N Winner-Picking Backtest equity curves" loading="lazy">
      </div>
      <div class="featured-body">
        <span class="featured-tag">Quantitative Finance · Python</span>
        <h3>S&amp;P 500 Top-N Winner-Picking Backtest</h3>
        <p>35-year point-in-time backtest, total-return benchmark audit, and Singapore dividend WHT impact analysis.</p>
      </div>
    </a>

    <a class="featured-card" href="{{ '/DS_files/investments_wont_make_you_rich.html' | relative_url }}">
      <div class="featured-thumb">
        <img src="{{ '/assets/images/investments_wont_make_you_rich/shovel_vs_return.png' | relative_url }}" alt="Savings rate versus rate of return simulation" loading="lazy">
      </div>
      <div class="featured-body">
        <span class="featured-tag">Personal Finance · Python</span>
        <h3>Why Passive Investing Won't Make You Rich</h3>
        <p>Compounding math, savings-rate dominance, inflation purchasing-power erosion, and Monte Carlo volatility drag.</p>
      </div>
    </a>
  </div>
</section>
