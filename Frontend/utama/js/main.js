

document.addEventListener('DOMContentLoaded', () => {
  
  if (typeof lucide !== 'undefined') {
    lucide.createIcons();
  }

  
  const loader = document.getElementById('loader');
  if (loader) {
    window.addEventListener('load', () => {
      setTimeout(() => {
        loader.classList.add('hidden');
        document.body.style.overflow = '';
      }, 800);
    });

    
    setTimeout(() => {
      loader.classList.add('hidden');
      document.body.style.overflow = '';
    }, 3000);
  }

  
  const navbar = document.getElementById('navbar');
  const navLinks = document.querySelectorAll('.nav-link[data-section]');
  const sections = document.querySelectorAll('section[id]');

  function handleNavbarScroll() {
    if (!navbar) return;
    if (window.scrollY > 80) {
      navbar.classList.add('scrolled');
    } else {
      navbar.classList.remove('scrolled');
    }
  }
  function highlightNavOnScroll() {
    const scrollY = window.scrollY + 200;

    sections.forEach(section => {
      const top = section.offsetTop;
      const height = section.offsetHeight;
      const id = section.getAttribute('id');

      if (scrollY >= top && scrollY < top + height) {
        navLinks.forEach(link => {
          link.classList.remove('active');
          if (link.getAttribute('data-section') === id) {
            link.classList.add('active');
          }
        });
      }
    });
  }

  window.addEventListener('scroll', () => {
    handleNavbarScroll();
    highlightNavOnScroll();
  }, { passive: true });

  handleNavbarScroll();

  
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
      const targetId = this.getAttribute('href');
      if (targetId === '#') return;

      const target = document.querySelector(targetId);
      if (target) {
        e.preventDefault();
        const offset = navbar ? navbar.offsetHeight : 0;
        const top = target.offsetTop - offset - 20;

        window.scrollTo({
          top: top,
          behavior: 'smooth'
        });

        
        closeMobileMenu();
      }
    });
  });

  
  const menuToggle = document.getElementById('menu-toggle');
  const mobileMenu = document.getElementById('mobile-menu');

  function closeMobileMenu() {
    if (menuToggle && mobileMenu) {
      menuToggle.classList.remove('active');
      mobileMenu.classList.remove('open');
      document.body.style.overflow = '';
    }
  }

  if (menuToggle && mobileMenu) {
    menuToggle.addEventListener('click', () => {
      const isOpen = mobileMenu.classList.contains('open');
      if (isOpen) {
        closeMobileMenu();
      } else {
        menuToggle.classList.add('active');
        mobileMenu.classList.add('open');
        document.body.style.overflow = 'hidden';
      }
    });
  }

  
  const readMoreBtn = document.getElementById('read-more-btn');
  const aboutExtra = document.getElementById('about-extra');

  if (readMoreBtn && aboutExtra) {
    readMoreBtn.addEventListener('click', () => {
      const isHidden = aboutExtra.classList.contains('hidden');
      aboutExtra.classList.toggle('hidden');

      const btnText = readMoreBtn.querySelector('span');
      if (btnText) {
        btnText.textContent = isHidden ? 'Read Less' : 'Read More';
      }
      const arrow = readMoreBtn.querySelector('[data-lucide]');
      if (arrow) {
        arrow.style.transform = isHidden ? 'rotate(90deg)' : 'rotate(0deg)';
      }
    });
  }

  
  const filterTabs = document.querySelectorAll('.filter-tab');
  const projectCards = document.querySelectorAll('.project-card');

  filterTabs.forEach(tab => {
    tab.addEventListener('click', () => {
      filterTabs.forEach(t => t.classList.remove('active'));
      tab.classList.add('active');

      const filter = tab.getAttribute('data-filter');

      projectCards.forEach(card => {
        const category = card.getAttribute('data-category') || '';
        const normalizedCategory = category.toLowerCase();
        const normalizedFilter = filter.toLowerCase();

        if (filter === 'all') {
          card.classList.remove('hidden-card');
          card.style.display = '';
        } else if (normalizedCategory.includes(normalizedFilter)) {
          card.classList.remove('hidden-card');
          card.style.display = '';
        } else {
          card.classList.add('hidden-card');
          card.style.display = 'none';
        }
      });
    });
  });

  
  const viewAllBtn = document.getElementById('view-all-projects');
  if (viewAllBtn) {
    viewAllBtn.addEventListener('click', () => {
      projectCards.forEach(card => {
        card.classList.remove('hidden-card');
        card.style.display = '';
      });
      filterTabs.forEach(t => t.classList.remove('active'));
      const allTab = document.querySelector('.filter-tab[data-filter="all"]');
      if (allTab) allTab.classList.add('active');
    });
  }

  
  const contactForm = document.getElementById('contact-form');

  if (contactForm) {
    const fields = {
      'contact-name': {
        validate: (val) => val.trim().length >= 2,
        error: 'Nama minimal 2 karakter'
      },
      'contact-email': {
        validate: (val) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val),
        error: 'Masukkan email yang valid'
      },
      'contact-subject': {
        validate: () => true,
        error: ''
      },
      'contact-message': {
        validate: (val) => val.trim().length >= 10,
        error: 'Pesan minimal 10 karakter'
      }
    };
    Object.keys(fields).forEach(fieldId => {
      const input = document.getElementById(fieldId);
      if (!input) return;

      const validate = () => {
        const config = fields[fieldId];
        const errorEl = document.querySelector(`.form-error[data-for="${fieldId}"]`);

        if (input.value.length === 0) {
          input.classList.remove('error', 'valid');
          if (errorEl) errorEl.textContent = '';
          return true;
        }

        const isValid = config.validate(input.value);
        input.classList.toggle('error', !isValid);
        input.classList.toggle('valid', isValid);

        if (errorEl) {
          errorEl.textContent = isValid ? '' : config.error;
        }

        return isValid;
      };

      input.addEventListener('blur', validate);
      input.addEventListener('input', () => {
        if (input.classList.contains('error')) {
          validate();
        }
      });
    });

   
    contactForm.addEventListener('submit', (e) => {
      let isValid = true;

      Object.keys(fields).forEach(fieldId => {
        const input = document.getElementById(fieldId);
        if (!input) return;

        const config = fields[fieldId];
        const errorEl = document.querySelector(`.form-error[data-for="${fieldId}"]`);

        if (input.hasAttribute('required') && !config.validate(input.value)) {
          isValid = false;
          input.classList.add('error');
          input.classList.remove('valid');
          if (errorEl) errorEl.textContent = config.error;
        }
      });

      if (!isValid) {
        e.preventDefault();
        const firstError = contactForm.querySelector('.error');
        if (firstError) {
          firstError.focus();
        }
      }
    });
  }

  
  const flashMessages = document.getElementById('flash-messages');
  if (flashMessages) {
    setTimeout(() => {
      flashMessages.style.transition = 'opacity 0.5s ease';
      flashMessages.style.opacity = '0';
      setTimeout(() => flashMessages.remove(), 500);
    }, 5000);
  }
});

