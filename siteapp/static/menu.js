function toggleMenuLinks() {
  var menu = document.getElementById('menuLinks');
  var overlay = document.getElementById('menuOverlay');
  var isActive = menu.classList.contains('active');
  if (!isActive) {
    menu.classList.add('active');
    overlay.classList.add('active');
  } else {
    menu.classList.remove('active');
    overlay.classList.remove('active');
  }
}

document.addEventListener('DOMContentLoaded', function() {
  var overlay = document.getElementById('menuOverlay');
  overlay.addEventListener('click', function() {
    document.getElementById('menuLinks').classList.remove('active');
    overlay.classList.remove('active');
  });
});