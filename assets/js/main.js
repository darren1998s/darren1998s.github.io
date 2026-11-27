(function () {
  var root = document.documentElement;
  var base = window.__SITE_BASE__ || '';

  // 1. Theme toggle
  var themeBtn = document.getElementById('theme-toggle');
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('theme', next); } catch (e) {}
    });
  }

  // 2. Mobile sidebar drawer
  var sidebar = document.getElementById('sidebar');
  var backdrop = document.getElementById('sidebar-backdrop');
  var sidebarToggle = document.getElementById('sidebar-toggle');
  function closeSidebar() {
    if (sidebar) sidebar.classList.remove('is-open');
    if (backdrop) backdrop.classList.remove('is-open');
  }
  if (sidebarToggle && sidebar) {
    sidebarToggle.addEventListener('click', function () {
      sidebar.classList.toggle('is-open');
      if (backdrop) backdrop.classList.toggle('is-open');
    });
  }
  if (backdrop) backdrop.addEventListener('click', closeSidebar);

  // 3. Highlight active sidebar link robustly (handles %20 vs space URLs)
  var currentPath = decodeURIComponent(window.location.pathname).replace(/index\.html$/, '');
  document.querySelectorAll('.sidebar a').forEach(function (link) {
    var linkPath = decodeURIComponent(new URL(link.href, window.location.origin).pathname).replace(/index\.html$/, '');
    if (linkPath === currentPath) {
      link.classList.add('is-current');
      var group = link.closest('.nav-group');
      if (group) group.classList.add('is-open');
    }
  });

  // 4. Wrap wide tables for horizontal scroll
  var docContent = document.getElementById('doc-content');
  if (docContent) {
    docContent.querySelectorAll('table').forEach(function (tbl) {
      if (!tbl.parentElement.classList.contains('table-scroll')) {
        var wrap = document.createElement('div');
        wrap.className = 'table-scroll';
        tbl.parentNode.insertBefore(wrap, tbl);
        wrap.appendChild(tbl);
      }
    });

    // 5. Copy buttons & collapsible code toggles
    var defaultCollapsed = docContent.getAttribute('data-collapse-code') === 'true';
    var codeWraps = [];
    var allCodeBtn = document.getElementById('toggle-all-code');
    var allCodeLabel = document.getElementById('toggle-all-code-label');

    docContent.querySelectorAll('pre').forEach(function (pre) {
      if (pre.querySelector('code.language-mermaid')) return;

      var code = pre.querySelector('code');
      var text = code ? code.innerText : pre.innerText;
      var lineCount = text.replace(/\n$/, '').split('\n').length;

      // Copy button
      var copyBtn = document.createElement('button');
      copyBtn.type = 'button';
      copyBtn.className = 'code-copy-btn';
      copyBtn.textContent = 'Copy';
      copyBtn.addEventListener('click', function () {
        navigator.clipboard.writeText(text).then(function () {
          copyBtn.textContent = 'Copied!';
          setTimeout(function () { copyBtn.textContent = 'Copy'; }, 1600);
        });
      });
      pre.appendChild(copyBtn);

      // Skip wrapping if author already manually placed it inside <details>
      if (pre.closest('details')) return;

      var blockTarget = pre.closest('.highlighter-rouge') || pre;
      var langMatch = (blockTarget.className + ' ' + (code ? code.className : '')).match(/language-([a-z0-9_+-]+)/i);
      var lang = langMatch ? langMatch[1] : 'code';

      var wrap = document.createElement('div');
      wrap.className = 'code-toggle-wrap' + (defaultCollapsed ? ' is-collapsed' : '');

      var bar = document.createElement('div');
      bar.className = 'code-toggle-bar';

      var meta = document.createElement('span');
      meta.className = 'code-toggle-meta';
      var pill = document.createElement('span');
      pill.className = 'code-lang-pill';
      pill.textContent = lang;
      var linesSpan = document.createElement('span');
      linesSpan.textContent = lineCount + (lineCount === 1 ? ' line' : ' lines');
      meta.appendChild(pill);
      meta.appendChild(linesSpan);

      var toggleBtn = document.createElement('button');
      toggleBtn.type = 'button';
      toggleBtn.className = 'code-toggle-btn';
      toggleBtn.setAttribute('aria-expanded', String(!defaultCollapsed));
      toggleBtn.textContent = defaultCollapsed ? 'Show code' : 'Hide code';

      toggleBtn.addEventListener('click', function () {
        var collapsed = wrap.classList.toggle('is-collapsed');
        toggleBtn.setAttribute('aria-expanded', String(!collapsed));
        toggleBtn.textContent = collapsed ? 'Show code' : 'Hide code';
        syncAllToggleLabel();
      });

      bar.appendChild(meta);
      bar.appendChild(toggleBtn);

      var body = document.createElement('div');
      body.className = 'code-toggle-body';

      blockTarget.parentNode.insertBefore(wrap, blockTarget);
      wrap.appendChild(bar);
      wrap.appendChild(body);
      body.appendChild(blockTarget);

      codeWraps.push({ wrap: wrap, btn: toggleBtn });
    });

    function syncAllToggleLabel() {
      if (!allCodeBtn || !allCodeLabel || codeWraps.length === 0) return;
      var anyCollapsed = codeWraps.some(function (c) { return c.wrap.classList.contains('is-collapsed'); });
      allCodeLabel.textContent = anyCollapsed ? 'Show all code' : 'Hide all code';
    }

    if (allCodeBtn && codeWraps.length > 0) {
      allCodeBtn.hidden = false;
      syncAllToggleLabel();
      allCodeBtn.addEventListener('click', function () {
        var shouldExpand = codeWraps.some(function (c) { return c.wrap.classList.contains('is-collapsed'); });
        codeWraps.forEach(function (c) {
          c.wrap.classList.toggle('is-collapsed', !shouldExpand);
          c.btn.setAttribute('aria-expanded', String(shouldExpand));
          c.btn.textContent = shouldExpand ? 'Hide code' : 'Show code';
        });
        syncAllToggleLabel();
      });
    }

    // 6. Auto-generate Right Rail TOC
    var tocList = document.getElementById('toc-list');
    if (tocList) {
      var headings = Array.from(docContent.querySelectorAll('h2, h3'));
      if (headings.length === 0) {
        var rail = tocList.closest('.toc-rail');
        if (rail) rail.style.display = 'none';
      } else {
        headings.forEach(function (h, idx) {
          if (!h.id) {
            h.id = 'section-' + idx + '-' + h.textContent.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
          }
          var li = document.createElement('li');
          li.className = h.tagName === 'H3' ? 'toc-h3' : 'toc-h2';
          var a = document.createElement('a');
          a.href = '#' + h.id;
          a.textContent = h.textContent;
          li.appendChild(a);
          tocList.appendChild(li);
        });

        var tocLinks = tocList.querySelectorAll('a');
        if ('IntersectionObserver' in window) {
          var observer = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
              if (entry.isIntersecting) {
                tocLinks.forEach(function (l) { l.classList.remove('is-active'); });
                var active = tocList.querySelector('a[href="#' + CSS.escape(entry.target.id) + '"]');
                if (active) active.classList.add('is-active');
              }
            });
          }, { rootMargin: '-80px 0px -70% 0px' });
          headings.forEach(function (h) { observer.observe(h); });
        }
      }
    }

    // 7. Image Lightbox
    var lightbox = document.getElementById('lightbox');
    var lbImg = document.getElementById('lightbox-img');
    var lbCap = document.getElementById('lightbox-caption');
    var lbClose = document.getElementById('lightbox-close');
    if (lightbox && lbImg) {
      docContent.querySelectorAll('img').forEach(function (img) {
        img.addEventListener('click', function () {
          lbImg.src = img.src;
          lbImg.alt = img.alt || '';
          if (lbCap) lbCap.textContent = img.alt || '';
          lightbox.hidden = false;
        });
      });
      function closeLb() { lightbox.hidden = true; lbImg.src = ''; }
      if (lbClose) lbClose.addEventListener('click', closeLb);
      lightbox.addEventListener('click', function (e) { if (e.target === lightbox) closeLb(); });
      document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !lightbox.hidden) closeLb(); });
    }
  }

  // 8. Prev / Next Pager
  var pager = document.getElementById('doc-pager');
  if (pager && Array.isArray(window.__NAV_ORDER__)) {
    var order = window.__NAV_ORDER__;
    var idx = order.findIndex(function (item) {
      return decodeURIComponent(item.url).replace(/index\.html$/, '') === currentPath;
    });
    if (idx !== -1) {
      var prev = idx > 0 ? order[idx - 1] : null;
      var next = idx < order.length - 1 ? order[idx + 1] : null;
      var html = '';
      if (prev) {
        html += '<a class="pager-link pager-prev" href="' + prev.url + '"><span class="pager-label">&larr; Previous</span><span class="pager-title">' + prev.title + '</span></a>';
      }
      if (next) {
        html += '<a class="pager-link pager-next" href="' + next.url + '"><span class="pager-label">Next &rarr;</span><span class="pager-title">' + next.title + '</span></a>';
      }
      pager.innerHTML = html;
      if (!html) pager.style.display = 'none';
    } else {
      pager.style.display = 'none';
    }
  }

  // 9. Search Modal
  var searchModal = document.getElementById('search-modal');
  var searchOpen = document.getElementById('search-open');
  var searchClose = document.getElementById('search-close');
  var searchInput = document.getElementById('search-input');
  var searchResults = document.getElementById('search-results');
  var searchIndex = null;

  function openSearch() {
    if (!searchModal) return;
    searchModal.hidden = false;
    setTimeout(function () { if (searchInput) searchInput.focus(); }, 20);
    if (!searchIndex) {
      fetch(base + '/search.json')
        .then(function (r) { return r.json(); })
        .then(function (data) { searchIndex = data; })
        .catch(function () { searchIndex = []; });
    }
  }

  function closeSearch() {
    if (searchModal) searchModal.hidden = true;
  }

  if (searchOpen) searchOpen.addEventListener('click', openSearch);
  if (searchClose) searchClose.addEventListener('click', closeSearch);
  if (searchModal) {
    searchModal.addEventListener('click', function (e) { if (e.target === searchModal) closeSearch(); });
  }

  document.addEventListener('keydown', function (e) {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      openSearch();
    } else if (e.key === '/' && document.activeElement.tagName !== 'INPUT' && document.activeElement.tagName !== 'TEXTAREA') {
      e.preventDefault();
      openSearch();
    } else if (e.key === 'Escape' && searchModal && !searchModal.hidden) {
      closeSearch();
    }
  });

  if (searchInput && searchResults) {
    searchInput.addEventListener('input', function () {
      var q = searchInput.value.trim().toLowerCase();
      if (!q) {
        searchResults.innerHTML = '<p class="search-hint">Type a keyword such as <code>autoencoder</code>, <code>SIR</code>, <code>ggplot</code>, or <code>pandas</code>.</p>';
        return;
      }
      if (!searchIndex) {
        searchResults.innerHTML = '<p class="search-hint">Loading search index...</p>';
        return;
      }
      var matches = searchIndex.filter(function (item) {
        return (item.title && item.title.toLowerCase().indexOf(q) !== -1) ||
               (item.excerpt && item.excerpt.toLowerCase().indexOf(q) !== -1);
      }).slice(0, 12);

      if (matches.length === 0) {
        searchResults.innerHTML = '<p class="search-hint">No matching pages found.</p>';
        return;
      }
      function esc(s) {
        return String(s).replace(/[&<>"']/g, function (c) {
          return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
        });
      }
      searchResults.innerHTML = matches.map(function (m) {
        return '<a class="search-item" href="' + encodeURI(decodeURI(m.url)) + '">' +
          '<div class="search-item-title">' + esc(m.title) + '</div>' +
          '<div class="search-item-excerpt">' + esc(m.excerpt || '') + '</div>' +
          '</a>';
      }).join('');
    });
  }
})();
