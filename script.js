(() => {
  for (const element of document.querySelectorAll('[data-year]')) element.textContent = new Date().getFullYear();
  const news = document.querySelector('[data-news]');
  if (news && window.SITE_CONTENT && Array.isArray(window.SITE_CONTENT.news)) {
    news.replaceChildren();
    for (const item of window.SITE_CONTENT.news) {
      const article = document.createElement('article'); article.className = 'news-item';
      const date = document.createElement('p'); date.className = 'news-date'; date.textContent = item.label;
      const text = document.createElement('p'); text.className = 'news-text'; text.textContent = item.text;
      article.append(date, text); news.append(article);
    }
  }
  // Only the portable review copy uses routing; the deployable site has four HTML pages.
  if (document.body.dataset.preview !== 'true') return;
  const names = { about: 'About', projects: 'Projects', contact: 'Contact', cv: 'CV' };
  function navigate() {
    const requested = window.location.hash.slice(1).toLowerCase();
    const page = Object.prototype.hasOwnProperty.call(names, requested) ? requested : 'about';
    for (const view of document.querySelectorAll('[data-preview-page]')) view.hidden = view.dataset.previewPage !== page;
    for (const link of document.querySelectorAll('nav [data-route]')) {
      if (link.dataset.route === page) link.setAttribute('aria-current', 'page');
      else link.removeAttribute('aria-current');
    }
    document.title = `${names[page]} · Jiaxiang Xue`;
    window.scrollTo({ top: 0, behavior: 'instant' });
  }
  window.addEventListener('hashchange', navigate);
  navigate();
})();
