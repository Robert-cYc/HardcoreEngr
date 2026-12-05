// ===== Search Toggle =====
const searchToggle = document.querySelector('.nav-search-toggle');
const searchOverlay = document.querySelector('.search-overlay');
const searchInput = document.querySelector('.search-overlay input');
const searchResultsEl = document.querySelector('.search-results');

function openSearch() {
  searchOverlay.classList.add('active');
  if (searchInput) {
    setTimeout(() => searchInput.focus(), 100);
  }
  document.body.style.overflow = 'hidden';
}

function closeSearch() {
  searchOverlay.classList.remove('active');
  if (searchResultsEl) {
    searchResultsEl.innerHTML = '';
  }
  document.body.style.overflow = '';
}

if (searchToggle && searchOverlay) {
  searchToggle.addEventListener('click', (e) => {
    e.preventDefault();
    openSearch();
  });
}

// Close search with Escape
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && searchOverlay && searchOverlay.classList.contains('active')) {
    closeSearch();
  }
});

// Close search when clicking outside or on the close text
if (searchOverlay) {
  searchOverlay.addEventListener('click', (e) => {
    if (e.target === searchOverlay) {
      closeSearch();
    }
  });
}
const searchClose = document.querySelector('.search-close');
if (searchClose) {
  searchClose.addEventListener('click', closeSearch);
}

// ===== Mobile Menu =====
const menuToggle = document.querySelector('.menu-toggle');
const nav = document.querySelector('.nav');

if (menuToggle && nav) {
  menuToggle.addEventListener('click', () => {
    const expanded = nav.classList.toggle('open');
    menuToggle.classList.toggle('active', expanded);
    menuToggle.setAttribute('aria-expanded', expanded);
    document.body.classList.toggle('nav-open', expanded);
  });
  // Close mobile menu when clicking a nav link
  nav.addEventListener('click', (e) => {
    if (e.target.tagName === 'A' && nav.classList.contains('open')) {
      nav.classList.remove('open');
      menuToggle.classList.remove('active');
      menuToggle.setAttribute('aria-expanded', 'false');
      document.body.classList.remove('nav-open');
    }
  });
}

// ===== Dark Mode Toggle =====
const themeToggle = document.getElementById('theme-toggle');
const body = document.documentElement;

function applyTheme(theme) {
  if (theme === 'dark') {
    body.classList.add('dark-mode');
    if (themeToggle) themeToggle.textContent = '☀️';
  } else {
    body.classList.remove('dark-mode');
    if (themeToggle) themeToggle.textContent = '🌙';
  }
}

function initTheme() {
  const stored = localStorage.getItem('theme');
  const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
  const initialTheme = stored || (prefersDark ? 'dark' : 'light');
  applyTheme(initialTheme);
}

function toggleTheme() {
  const isDark = body.classList.contains('dark-mode');
  const newTheme = isDark ? 'light' : 'dark';
  localStorage.setItem('theme', newTheme);
  applyTheme(newTheme);
}

if (themeToggle) {
  themeToggle.addEventListener('click', (e) => {
    e.preventDefault();
    toggleTheme();
  });
}

// ===== Static Site Search (Fuse.js with Native Fallback) =====
let fuse = null;
let searchIndexCache = null;

async function loadSearchIndex() {
  if (window.__searchIndexPromise) return window.__searchIndexPromise;

  window.__searchIndexPromise = (async () => {
    // Try fetch first (works when served via HTTP)
    try {
      const response = await fetch('./search-index.json');
      if (response.ok) return await response.json();
    } catch (e) {
      // fetch fails on file:// protocol, fall through to XHR
    }

    // Fallback: XMLHttpRequest (works better with file:// protocol)
    return new Promise((resolve, reject) => {
      const xhr = new XMLHttpRequest();
      xhr.open('GET', './search-index.json', true);
      xhr.onreadystatechange = function() {
        if (xhr.readyState === 4) {
          if ((xhr.status === 200 || xhr.status === 0) && xhr.responseText) {
            try {
              resolve(JSON.parse(xhr.responseText));
            } catch (e) {
              reject(new Error('Failed to parse search index'));
            }
          } else {
            reject(new Error('Failed to load search index'));
          }
        }
      };
      xhr.send();
    });
  })();

  return window.__searchIndexPromise;
}

function nativeSearch(index, query) {
  const terms = query.toLowerCase().split(/\s+/).filter(Boolean);
  if (!terms.length) return [];
  return index
    .map(item => {
      const title = (item.title || '').toLowerCase();
      const excerpt = (item.excerpt || item.description || '').toLowerCase();
      const tags = (item.tags || []).join(' ').toLowerCase();
      let score = 0;
      for (const term of terms) {
        if (title.includes(term)) score += 3;
        else if (tags.includes(term)) score += 2;
        else if (excerpt.includes(term)) score += 1;
        else return null;
      }
      return { item, score };
    })
    .filter(Boolean)
    .sort((a, b) => b.score - a.score);
}

async function initSearch() {
  if (!searchInput) return;

  try {
    const index = await loadSearchIndex();
    searchIndexCache = index;

    if (window.Fuse) {
      fuse = new Fuse(index, {
        keys: ['title', 'excerpt', 'tags'],
        threshold: 0.35,
        includeScore: true,
        minMatchCharLength: 2,
      });
    }

    // Debounced search
    let searchTimeout;
    searchInput.addEventListener('input', (e) => {
      clearTimeout(searchTimeout);
      const query = e.target.value.trim();
      if (query.length < 2) {
        if (searchResultsEl) searchResultsEl.innerHTML = '';
        return;
      }
      searchTimeout = setTimeout(() => {
        const results = fuse
          ? fuse.search(query)
          : (searchIndexCache ? nativeSearch(searchIndexCache, query) : []);
        renderSearchResults(results);
      }, 200);
    });
  } catch (err) {
    console.warn('Search initialization failed:', err);
    if (searchResultsEl) {
      searchResultsEl.innerHTML = '<div class="search-no-results">搜尋功能未就緒，請使用 HTTP 伺服器開啟此網站</div>';
    }
  }
}

function renderSearchResults(results) {
  if (!searchResultsEl) return;

  if (results.length === 0) {
    searchResultsEl.innerHTML = '<div class="search-no-results">找不到相關文章</div>';
    return;
  }

  const html = results.slice(0, 8).map(r => {
    const item = r.item;
    let itemImg = item.image || './images/og-image.png';
    if (!itemImg.startsWith('./') && !itemImg.startsWith('/') && !itemImg.startsWith('http')) {
      itemImg = './' + itemImg;
    }
    const href = item.url.startsWith('./') || item.url.startsWith('http') ? item.url : ('./' + item.url);
    return `
      <a href="${href}" class="search-result-item">
        <img src="${itemImg}" alt="" loading="lazy">
        <div>
          <span class="search-result-title">${item.title}</span>
          <span class="search-result-excerpt">${item.excerpt || item.description || ''}</span>
        </div>
      </a>
    `;
  }).join('');

  searchResultsEl.innerHTML = html;
}

// Close search when navigating to a result
if (searchResultsEl) {
  searchResultsEl.addEventListener('click', (e) => {
    const link = e.target.closest('a[href]');
    if (link) {
      closeSearch();
    }
  });
}

// ===== Table of Contents & Scrollspy (article pages) =====
function initTOC() {
  const articleBody = document.querySelector('.article-body');
  if (!articleBody) return;

  const headings = articleBody.querySelectorAll('h2, h3');
  if (headings.length < 2) return; // Skip TOC for short articles without enough structure

  // Ensure each heading has a distinct ID for anchor navigation
  headings.forEach((heading, index) => {
    if (!heading.id) {
      heading.id = `toc-${index + 1}`;
    }
  });

  // Build TOC Nav Container
  const tocContainer = document.createElement('nav');
  tocContainer.className = 'toc';
  tocContainer.setAttribute('aria-label', '文章目錄導航');

  // TOC Header (Icon + Title + Chapter Count + Mobile Accordion Button)
  const tocHeader = document.createElement('div');
  tocHeader.className = 'toc-header';

  const titleWrap = document.createElement('div');
  titleWrap.className = 'toc-title-wrap';

  const iconSpan = document.createElement('span');
  iconSpan.className = 'toc-icon';
  iconSpan.textContent = '📑';

  const titleEl = document.createElement('span');
  titleEl.className = 'toc-title';
  titleEl.textContent = '文章目錄';

  const countBadge = document.createElement('span');
  countBadge.className = 'toc-count-badge';
  countBadge.textContent = `${headings.length} 個章節`;

  titleWrap.appendChild(iconSpan);
  titleWrap.appendChild(titleEl);
  titleWrap.appendChild(countBadge);

  const toggleBtn = document.createElement('button');
  toggleBtn.className = 'toc-toggle-btn';
  toggleBtn.setAttribute('aria-label', '切換目錄展開');
  toggleBtn.setAttribute('aria-expanded', 'false');

  const toggleText = document.createElement('span');
  toggleText.className = 'toc-toggle-text';
  toggleText.textContent = '展開';

  const toggleArrow = document.createElement('span');
  toggleArrow.className = 'toc-arrow';
  toggleArrow.textContent = '▾';

  toggleBtn.appendChild(toggleText);
  toggleBtn.appendChild(toggleArrow);

  tocHeader.appendChild(titleWrap);
  tocHeader.appendChild(toggleBtn);
  tocContainer.appendChild(tocHeader);

  // TOC List
  const tocList = document.createElement('ul');
  tocList.className = 'toc-list';

  headings.forEach((heading) => {
    const listItem = document.createElement('li');
    if (heading.tagName === 'H3') {
      listItem.classList.add('toc-sub');
    }

    const link = document.createElement('a');
    link.href = `#${heading.id}`;
    link.textContent = heading.textContent.trim();
    link.dataset.target = heading.id;

    listItem.appendChild(link);
    tocList.appendChild(listItem);
  });

  tocContainer.appendChild(tocList);

  // Wrap article body in modern two-column layout
  const articleParent = articleBody.parentNode;
  const nextSibling = articleBody.nextSibling;

  const wrapper = document.createElement('div');
  wrapper.className = 'article-layout';

  const mainContent = document.createElement('div');
  mainContent.className = 'article-main';

  // Move articleBody into mainContent
  mainContent.appendChild(articleBody);

  // Main content on left, TOC on right
  wrapper.appendChild(mainContent);
  wrapper.appendChild(tocContainer);

  if (nextSibling) {
    articleParent.insertBefore(wrapper, nextSibling);
  } else {
    articleParent.appendChild(wrapper);
  }

  // Mobile Collapsible State Management (< 1100px)
  function syncMobileState() {
    if (window.innerWidth < 1100) {
      if (!tocContainer.classList.contains('is-expanded')) {
        tocContainer.classList.add('is-collapsed');
        toggleText.textContent = '展開';
        toggleBtn.setAttribute('aria-expanded', 'false');
      }
    } else {
      tocContainer.classList.remove('is-collapsed');
      toggleBtn.setAttribute('aria-expanded', 'true');
    }
  }
  syncMobileState();

  toggleBtn.addEventListener('click', () => {
    const isCollapsed = tocContainer.classList.contains('is-collapsed');
    if (isCollapsed) {
      tocContainer.classList.remove('is-collapsed');
      tocContainer.classList.add('is-expanded');
      toggleText.textContent = '收合';
      toggleBtn.setAttribute('aria-expanded', 'true');
    } else {
      tocContainer.classList.add('is-collapsed');
      tocContainer.classList.remove('is-expanded');
      toggleText.textContent = '展開';
      toggleBtn.setAttribute('aria-expanded', 'false');
    }
  });

  // Smooth click interaction
  const tocLinks = tocList.querySelectorAll('a');
  tocLinks.forEach((link) => {
    link.addEventListener('click', (e) => {
      const targetId = link.dataset.target;
      const targetEl = document.getElementById(targetId);
      if (targetEl) {
        e.preventDefault();
        targetEl.scrollIntoView({ behavior: 'smooth' });
        history.pushState(null, '', `#${targetId}`);
        setActiveHeading(targetId);

        // Auto collapse on mobile after selecting section
        if (window.innerWidth < 1100) {
          tocContainer.classList.add('is-collapsed');
          tocContainer.classList.remove('is-expanded');
          toggleText.textContent = '展開';
          toggleBtn.setAttribute('aria-expanded', 'false');
        }
      }
    });
  });

  // 60fps RequestAnimationFrame Scrollspy
  const headingList = Array.from(headings);
  function setActiveHeading(activeId) {
    let matchedLink = null;
    tocLinks.forEach((link) => {
      if (link.dataset.target === activeId) {
        link.classList.add('active');
        matchedLink = link;
      } else {
        link.classList.remove('active');
      }
    });

    // Auto-scroll TOC container if link is out of view on desktop
    if (matchedLink && window.innerWidth >= 1100 && tocContainer.scrollHeight > tocContainer.clientHeight) {
      const linkTop = matchedLink.offsetTop;
      const linkHeight = matchedLink.offsetHeight;
      const tocScroll = tocContainer.scrollTop;
      const tocHeight = tocContainer.clientHeight;

      if (linkTop < tocScroll + 40 || linkTop + linkHeight > tocScroll + tocHeight - 40) {
        tocContainer.scrollTo({
          top: linkTop - (tocHeight / 2) + (linkHeight / 2),
          behavior: 'smooth'
        });
      }
    }
  }

  let ticking = false;
  function updateScrollspy() {
    const scrollY = window.scrollY;
    const viewportHeight = window.innerHeight;
    const docHeight = document.documentElement.scrollHeight;

    // Bottom of the page: activate the last heading
    if (scrollY + viewportHeight >= docHeight - 80) {
      if (headingList.length > 0) {
        setActiveHeading(headingList[headingList.length - 1].id);
      }
      ticking = false;
      return;
    }

    // Offset line: 140px below top of viewport
    const offsetLine = 140;
    let currentActiveId = null;

    for (let i = 0; i < headingList.length; i++) {
      const h = headingList[i];
      const rect = h.getBoundingClientRect();
      if (rect.top <= offsetLine) {
        currentActiveId = h.id;
      } else {
        break;
      }
    }

    if (!currentActiveId && headingList.length > 0) {
      const firstRect = headingList[0].getBoundingClientRect();
      if (firstRect.top < viewportHeight * 0.5) {
        currentActiveId = headingList[0].id;
      }
    }

    if (currentActiveId) {
      setActiveHeading(currentActiveId);
    }

    ticking = false;
  }

  function onScroll() {
    if (!ticking) {
      window.requestAnimationFrame(updateScrollspy);
      ticking = true;
    }
  }

  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', () => {
    syncMobileState();
    onScroll();
  }, { passive: true });

  // Initial calculation
  updateScrollspy();
}

// ===== Marquee: Local Curated Quotes (Zero Failed External Requests) =====
const defaultQuotes = [
  { content: "Talk is cheap. Show me the code.", author: "Linus Torvalds", translation: "少說廢話，秀出程式碼。" },
  { content: "Stay hungry, stay foolish.", author: "Steve Jobs", translation: "求知若飢，虛心若愚。" },
  { content: "Code is like humor. You know it's good when it's clean.", author: "Cory House", translation: "程式碼就像笑話，乾淨簡潔才好笑。" },
  { content: "Make it work, make it right, make it fast.", author: "Kent Beck", translation: "先讓它動；再讓它正確；最後再讓它快。" },
  { content: "Premature optimization is the root of all evil.", author: "Donald Knuth", translation: "過早最佳化是萬惡之源。" },
  { content: "Programs must be written for people to read, and only incidentally for machines to execute.", author: "Harold Abelson", translation: "程式的可讀性比機器執行更重要。" },
  { content: "The best code is no code at all.", author: "Dave Thomas", translation: "最好的程式碼就是不需要寫的程式碼。" },
  { content: "Any fool can write code that a computer can understand. Good programmers write code that humans can understand.", author: "Martin Fowler", translation: "任何人都能寫出電腦懂的程式，好工程師寫的是人也能懂的程式。" },
  { content: "The best error message is the one that never happens.", author: "Thomas Fuchs", translation: "最好的錯誤提示，是永遠不會發生的那一個。" },
  { content: "Debugging is like being the detective in a crime movie where the murderer is your code.", author: "Filipe Fortes", translation: "除錯就像偵探片，而兇手就是你自己寫的程式碼。" },
  { content: "First, solve the problem. Then, write the code.", author: "John Johnson", translation: "先徹底解決問題，再動手寫程式。" },
  { content: "Simplicity is the soul of efficiency.", author: "Austin Freeman", translation: "簡潔是效率的靈魂。" },
  { content: "It works on my machine!", author: "Every developer ever", translation: "在我電腦上明明跑得好好的！" },
  { content: "The best way to predict the future is to invent it.", author: "Alan Kay", translation: "預測未來最好的方法，就是親手創造它。" },
  { content: "If you can't explain it simply, you don't understand it well enough.", author: "Albert Einstein", translation: "如果你無法簡單解釋它，代表你還不夠理解。" },
  { content: "I have not failed. I've just found 10,000 ways that won't work.", author: "Thomas Edison", translation: "我沒有失敗，只是發現了 10,000 種行不通的方法。" },
  { content: "The only way to learn a programming language is by writing code.", author: "Bjarne Stroustrup", translation: "學會一門程式語言唯一的方法，就是親自寫出程式碼。" },
  { content: "Any sufficiently advanced technology is indistinguishable from magic.", author: "Arthur C. Clarke", translation: "任何足夠先進的技術，都與魔法無異。" },
  { content: "Code every day. Keep it simple. Build for tomorrow.", author: "John Resig", translation: "天天寫程式，保持簡單，為明天打造。" },
  { content: "Premature pessimization is the root of mediocre performance.", author: "Rob Pike", translation: "過早悲觀是平庸效能的根源。" },
  { content: "Done is better than perfect.", author: "Sheryl Sandberg", translation: "完成比完美更重要。" },
  { content: "May the Force be with you.", author: "Star Wars", translation: "願原力與你同在。" },
  { content: "There is no spoon.", author: "The Matrix", translation: "世上本無湯匙。" },
  { content: "Elementary, my dear Watson.", author: "Sherlock Holmes", translation: "這顯而易見，我親愛的華生。" },
  { content: "To infinity and beyond!", author: "Toy Story", translation: "飛向宇宙，浩瀚無垠！" },
];

let lastQuoteIndex = -1;
function getNextQuote() {
  let idx;
  do {
    idx = Math.floor(Math.random() * defaultQuotes.length);
  } while (idx === lastQuoteIndex && defaultQuotes.length > 1);
  lastQuoteIndex = idx;
  return defaultQuotes[idx];
}

function renderQuote(container, quote) {
  container.style.opacity = '0';
  setTimeout(() => {
    if (quote.translation) {
      container.textContent = `❝ ${quote.content} ❞ — ${quote.author}  |  ❝ ${quote.translation} ❞`;
    } else {
      container.textContent = `❝ ${quote.content} ❞ — ${quote.author}`;
    }
    container.style.animation = 'none';
    container.offsetHeight; // trigger reflow
    container.style.animation = '';
    container.style.opacity = '1';
  }, 350);
}

function initMarquee() {
  const container = document.querySelector('.marquee-content');
  if (!container) return;

  renderQuote(container, getNextQuote());

  setInterval(() => {
    if (document.hidden) return;
    renderQuote(container, getNextQuote());
  }, 25000);
}

// ===== Init =====
document.addEventListener('DOMContentLoaded', () => {
  initTheme();
  initSearch();
  initTOC();
  initMarquee();
});
