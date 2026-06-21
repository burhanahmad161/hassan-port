// Navbar scroll effect
const navbar = document.getElementById('navbar');
window.addEventListener('scroll', () => {
  navbar.classList.toggle('scrolled', window.scrollY > 40);
});

// Mobile nav
const toggle = document.getElementById('navToggle');
const mobileNav = document.createElement('div');
mobileNav.className = 'mobile-nav';

const links = ['about', 'education', 'skills', 'experience', 'projects', 'contact'];
links.forEach(id => {
  const a = document.createElement('a');
  a.href = `#${id}`;
  a.textContent = id.charAt(0).toUpperCase() + id.slice(1);
  a.addEventListener('click', () => mobileNav.classList.remove('open'));
  mobileNav.appendChild(a);
});
document.body.appendChild(mobileNav);
toggle.addEventListener('click', () => mobileNav.classList.toggle('open'));

// Intersection Observer for reveal animations
const observer = new IntersectionObserver((entries) => {
  entries.forEach(e => { if (e.isIntersecting) e.target.classList.add('visible'); });
}, { threshold: 0.1 });

document.querySelectorAll('.timeline-card, .skill-card, .project-card, .info-card').forEach(el => {
  el.style.opacity = '0';
  el.style.transform = 'translateY(20px)';
  el.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
  observer.observe(el);
});

document.addEventListener('DOMContentLoaded', () => {
  const style = document.createElement('style');
  style.textContent = '.visible { opacity: 1 !important; transform: translateY(0) !important; }';
  document.head.appendChild(style);
});

// Active nav link on scroll
const sections = document.querySelectorAll('section[id]');
const navAnchors = document.querySelectorAll('.nav-links a');
window.addEventListener('scroll', () => {
  let current = '';
  sections.forEach(sec => {
    if (window.scrollY >= sec.offsetTop - 120) current = sec.getAttribute('id');
  });
  navAnchors.forEach(a => {
    a.classList.remove('active');
    if (a.getAttribute('href') === `#${current}`) a.classList.add('active');
  });
});
