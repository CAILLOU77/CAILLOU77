const catalog = document.querySelector('#proyectos');
const buttons = document.querySelectorAll('[data-skill]');
const projects = [...catalog.querySelectorAll('article')];
const counter = document.querySelector('#projectCount');
function show(skill) {
  buttons.forEach(btn => btn.setAttribute('aria-pressed', String(skill === btn.dataset.skill)));
  for (const item of projects) {
    item.hidden = skill !== 'all' && !item.dataset.tags.split(' ').includes(skill);
  }
  counter.textContent = `${projects.filter(item => !item.hidden).length} de ${projects.length}`;
}
buttons.forEach(btn => btn.addEventListener('click', () => show(btn.dataset.skill)));
function revealAnchor() {
  const article = document.getElementById(location.hash.slice(1));
  if (article && projects.includes(article) && article.hidden) {
    show('all');
    article.scrollIntoView();
  }
}
window.addEventListener('hashchange', revealAnchor);
show('all');
