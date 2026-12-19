document.addEventListener('DOMContentLoaded', () => {
  const STORAGE_KEY = 'itpe_flashcard_srs';
  const INTERVALS = [1, 3, 7, 14, 30, 60];
  const scriptUrl = document.querySelector('script[src*="app.js"]')?.src || window.location.href;
  const dataUrl = new URL('data.json?v=20261220-1', new URL('.', scriptUrl));

  const state = {
    cards: [],
    visibleCards: [],
    results: loadResults(),
    category: 'all',
    scope: 'due',
    index: 0,
    revealed: false
  };

  const element = {
    category: document.getElementById('category-select'),
    scope: document.getElementById('scope-select'),
    shuffle: document.getElementById('shuffle-button'),
    position: document.getElementById('position'),
    knownCount: document.getElementById('known-count'),
    againCount: document.getElementById('again-count'),
    progress: document.getElementById('progress-value'),
    empty: document.getElementById('empty-state'),
    card: document.getElementById('card'),
    cardCategory: document.getElementById('card-category'),
    cardState: document.getElementById('card-state'),
    title: document.getElementById('card-title'),
    reveal: document.getElementById('reveal-button'),
    answer: document.getElementById('card-answer'),
    definition: document.getElementById('card-definition'),
    keywordsSection: document.getElementById('keywords-section'),
    keywords: document.getElementById('card-keywords'),
    mnemonicsSection: document.getElementById('mnemonics-section'),
    mnemonics: document.getElementById('card-mnemonics'),
    again: document.getElementById('again-button'),
    known: document.getElementById('known-button'),
    previous: document.getElementById('previous-button'),
    next: document.getElementById('next-button'),
    reset: document.getElementById('reset-button')
  };

  function loadResults() {
    try {
      const current = localStorage.getItem(STORAGE_KEY);
      if (!current) {
        const legacyRatings = JSON.parse(localStorage.getItem('itpe_flashcard_ratings') || '{}');
        const legacySchedules = JSON.parse(localStorage.getItem('itpe_flashcard_schedules') || '{}');
        return Object.fromEntries(Object.keys(legacySchedules).map((id) => {
          const schedule = legacySchedules[id];
          return [id, {
            status: legacyRatings[id] === 'hard' ? 'again' : 'known',
            interval: schedule.intervalDays || 0,
            due: schedule.dueAt ? new Date(schedule.dueAt).getTime() : 0
          }];
        }));
      }
      const saved = JSON.parse(current);
      return Object.fromEntries(Object.entries(saved).map(([id, value]) => {
        if (typeof value === 'string') return [id, { status: value, interval: 0, due: 0 }];
        return [id, value];
      }));
    } catch (error) {
      console.warn('학습 기록을 불러오지 못했습니다.', error);
      return {};
    }
  }

  function startOfToday() {
    const date = new Date();
    date.setHours(0, 0, 0, 0);
    return date.getTime();
  }

  function nextDueDate(interval) {
    const date = new Date();
    date.setHours(0, 0, 0, 0);
    date.setDate(date.getDate() + interval);
    return date.getTime();
  }

  function isDue(card) {
    const record = state.results[card.id];
    return !record || !record.due || record.due <= Date.now();
  }

  function saveResults() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state.results));
    } catch (error) {
      console.warn('학습 기록을 저장하지 못했습니다.', error);
    }
  }

  function plainText(value = '') {
    return String(value)
      .replace(/\*\*/g, '')
      .replace(/`/g, '')
      .replace(/<[^>]*>/g, '')
      .trim();
  }

  function keywordItems(value = '') {
    return String(value)
      .split(/,|·|\n/)
      .map((item) => plainText(item))
      .filter(Boolean)
      .slice(0, 10);
  }

  function fillList(container, values) {
    container.replaceChildren();
    values.forEach((value) => {
      const item = document.createElement('li');
      item.textContent = plainText(value);
      container.appendChild(item);
    });
  }

  function populateCategories() {
    const categories = new Map();
    state.cards.forEach((card) => categories.set(card.category_id, card.category_name));
    [...categories.entries()]
      .sort(([left], [right]) => left.localeCompare(right))
      .forEach(([id, name]) => {
        const option = document.createElement('option');
        option.value = id;
        option.textContent = name;
        element.category.appendChild(option);
      });
  }

  function applyFilters() {
    state.visibleCards = state.cards.filter((card) => {
      const categoryMatches = state.category === 'all' || card.category_id === state.category;
      const result = state.results[card.id];
      const scopeMatches = state.scope === 'all'
        || (state.scope === 'due' && isDue(card))
        || (state.scope === 'again' && result?.status === 'again');
      return categoryMatches && scopeMatches;
    });
    state.index = 0;
    state.revealed = false;
    render();
  }

  function currentCard() {
    return state.visibleCards[state.index];
  }

  function renderStats() {
    const relevantCards = state.cards.filter((card) => state.category === 'all' || card.category_id === state.category);
    const known = relevantCards.filter((card) => state.results[card.id]?.status === 'known').length;
    const again = relevantCards.filter((card) => state.results[card.id]?.status === 'again').length;
    const answered = known + again;
    const percentage = relevantCards.length ? Math.round((answered / relevantCards.length) * 100) : 0;

    element.knownCount.textContent = known;
    element.againCount.textContent = again;
    element.progress.style.width = `${percentage}%`;
  }

  function render() {
    const card = currentCard();
    const hasCard = Boolean(card);
    element.empty.hidden = hasCard;
    element.card.hidden = !hasCard;
    element.previous.disabled = !hasCard || state.visibleCards.length < 2;
    element.next.disabled = !hasCard || state.visibleCards.length < 2;
    element.position.textContent = hasCard ? `${state.index + 1} / ${state.visibleCards.length}` : `0 / ${state.visibleCards.length}`;
    renderStats();

    if (!card) return;

    const record = state.results[card.id];
    const keywords = keywordItems(card.keywords);
    const mnemonics = Array.isArray(card.mnemonics) ? card.mnemonics.filter(Boolean).slice(0, 3) : [];

    element.cardCategory.textContent = card.category_name;
    element.cardState.textContent = record?.status === 'known'
      ? `${record.interval}일 후 복습`
      : record?.status === 'again' ? '재학습' : '미응답';
    element.cardState.dataset.result = record?.status || 'unseen';
    element.title.textContent = card.title;
    element.definition.textContent = plainText(card.definition);
    fillList(element.keywords, keywords);
    fillList(element.mnemonics, mnemonics);
    element.keywordsSection.hidden = keywords.length === 0;
    element.mnemonicsSection.hidden = mnemonics.length === 0;
    element.answer.hidden = !state.revealed;
    element.reveal.hidden = state.revealed;
    element.reveal.focus({ preventScroll: true });
  }

  function revealAnswer() {
    if (!currentCard() || state.revealed) return;
    state.revealed = true;
    element.answer.hidden = false;
    element.reveal.hidden = true;
    element.again.focus({ preventScroll: true });
  }

  function move(offset) {
    if (!state.visibleCards.length) return;
    state.index = (state.index + offset + state.visibleCards.length) % state.visibleCards.length;
    state.revealed = false;
    render();
  }

  function rate(result) {
    const card = currentCard();
    if (!card || !state.revealed) return;
    const previous = state.results[card.id] || {};
    if (result === 'again') {
      state.results[card.id] = { status: 'again', interval: 0, due: startOfToday() };
    } else {
      const currentInterval = previous.status === 'known' ? previous.interval || 0 : 0;
      const nextInterval = INTERVALS.find((interval) => interval > currentInterval) || INTERVALS[INTERVALS.length - 1];
      state.results[card.id] = { status: 'known', interval: nextInterval, due: nextDueDate(nextInterval) };
    }
    saveResults();

    if (result === 'again') {
      const [repeatCard] = state.visibleCards.splice(state.index, 1);
      const repeatAt = Math.min(state.index + 5, state.visibleCards.length);
      state.visibleCards.splice(repeatAt, 0, repeatCard);
      if (state.index >= state.visibleCards.length) state.index = 0;
      state.revealed = false;
      render();
      return;
    }

    if (state.scope === 'due' || state.scope === 'again') {
      state.visibleCards.splice(state.index, 1);
      if (state.index >= state.visibleCards.length) state.index = 0;
      state.revealed = false;
      render();
      return;
    }
    move(1);
  }

  function shuffleCards() {
    for (let index = state.visibleCards.length - 1; index > 0; index -= 1) {
      const randomIndex = Math.floor(Math.random() * (index + 1));
      [state.visibleCards[index], state.visibleCards[randomIndex]] = [state.visibleCards[randomIndex], state.visibleCards[index]];
    }
    state.index = 0;
    state.revealed = false;
    render();
  }

  element.category.addEventListener('change', () => {
    state.category = element.category.value;
    applyFilters();
  });
  element.scope.addEventListener('change', () => {
    state.scope = element.scope.value;
    applyFilters();
  });
  element.shuffle.addEventListener('click', shuffleCards);
  element.reveal.addEventListener('click', revealAnswer);
  element.again.addEventListener('click', () => rate('again'));
  element.known.addEventListener('click', () => rate('known'));
  element.previous.addEventListener('click', () => move(-1));
  element.next.addEventListener('click', () => move(1));
  element.reset.addEventListener('click', () => {
    if (!window.confirm('모든 카드의 학습 기록을 초기화할까요?')) return;
    state.results = {};
    saveResults();
    applyFilters();
  });

  document.addEventListener('keydown', (event) => {
    if (event.target.matches('select')) return;
    if (event.code === 'Space') {
      if (event.target.matches('button')) return;
      event.preventDefault();
      revealAnswer();
    } else if (event.key === 'ArrowLeft') {
      move(-1);
    } else if (event.key === 'ArrowRight') {
      move(1);
    } else if (event.key === '1') {
      rate('again');
    } else if (event.key === '2') {
      rate('known');
    }
  });

  fetch(dataUrl, { cache: 'no-store' })
    .then((response) => {
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      return response.json();
    })
    .then((data) => {
      state.cards = Array.isArray(data) ? data : data.cards || [];
      populateCategories();
      applyFilters();
    })
    .catch((error) => {
      console.error('플래시카드 데이터를 불러오지 못했습니다.', error);
      element.card.hidden = true;
      element.empty.hidden = false;
      element.empty.querySelector('h2').textContent = '카드를 불러오지 못했습니다.';
      element.empty.querySelector('p').textContent = '잠시 후 다시 시도해 주세요.';
    });
});
