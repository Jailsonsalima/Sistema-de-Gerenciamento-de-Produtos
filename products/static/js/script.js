//pega o ano atual para o footer.html
document.getElementById('ano').textContent = new Date().getFullYear();


function toggleMenu() {
  const menu = document.getElementById('menu');
  const toggle = document.getElementById('menu-toggle');

  menu.classList.toggle('active');
  toggle.textContent = menu.classList.contains('active') ? '✖' : '☰';

}