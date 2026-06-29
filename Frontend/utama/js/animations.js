

document.addEventListener('DOMContentLoaded', () => {

 
  if (typeof AOS !== 'undefined') {
    AOS.init({
      duration: 800,
      easing: 'ease-out-cubic',
      once: true,
      offset: 80,
      disable: false,
    });
  }

  
  const hasGSAP = typeof gsap !== 'undefined';
  const hasScrollTrigger = hasGSAP && typeof ScrollTrigger !== 'undefined';

  if (hasGSAP && hasScrollTrigger) {
    gsap.registerPlugin(ScrollTrigger);
  }

  
  if (hasGSAP) {
    const heroTl = gsap.timeline({ delay: 1 });

    heroTl
      .to('#hero-greeting', {
        opacity: 1,
        y: 0,
        duration: 0.8,
        ease: 'power3.out',
      }, 0)
      .fromTo('#hero-greeting', { y: 20 }, { y: 0, duration: 0.8, ease: 'power3.out' }, 0)
      .to('#hero-name', {
        opacity: 1,
        duration: 0.8,
        ease: 'power3.out',
      }, 0.2)
      .fromTo('#hero-name', { y: 30 }, { y: 0, duration: 0.8, ease: 'power3.out' }, 0.2)
      .to('#hero-bio', {
        opacity: 1,
        duration: 0.8,
        ease: 'power3.out',
      }, 0.4)
      .fromTo('#hero-bio', { y: 20 }, { y: 0, duration: 0.8, ease: 'power3.out' }, 0.4)
      .to('#hero-cta', {
        opacity: 1,
        duration: 0.8,
        ease: 'power3.out',
      }, 0.6)
      .fromTo('#hero-cta', { y: 20 }, { y: 0, duration: 0.8, ease: 'power3.out' }, 0.6);

  
    if (hasScrollTrigger) {
      gsap.to('#hero-bg-text', {
        yPercent: 30,
        ease: 'none',
        scrollTrigger: {
          trigger: '#hero',
          start: 'top top',
          end: 'bottom top',
          scrub: 1.5,
        }
      });

     
      gsap.to('#hero', {
        backgroundPositionY: '30%',
        ease: 'none',
        scrollTrigger: {
          trigger: '#hero',
          start: 'top top',
          end: 'bottom top',
          scrub: 1,
        }
      });
    }
  } else {
    
    ['#hero-greeting', '#hero-name', '#hero-bio', '#hero-cta'].forEach(sel => {
      const el = document.querySelector(sel);
      if (el) el.style.opacity = '1';
    });
  }

 
  const typewriterEl = document.getElementById('typewriter');
  if (typewriterEl) {
    const roles = [
      'Sistem Informasi Student',
      'IT Analyst',
      'Multimedia Technician',
      'Network Ops',
      'System Analyst',
    ];

    let roleIndex = 0;
    let charIndex = 0;
    let isDeleting = false;
    let typingSpeed = 80;

    function typewrite() {
      const currentRole = roles[roleIndex];

      if (!isDeleting) {
        typewriterEl.textContent = currentRole.substring(0, charIndex + 1);
        charIndex++;

        if (charIndex === currentRole.length) {
          isDeleting = true;
          typingSpeed = 2000;
        } else {
          typingSpeed = 80 + Math.random() * 40;
        }
      } else {
        if (typingSpeed === 2000) {
          typingSpeed = 40;
          setTimeout(typewrite, 2000);
          return;
        }

        typewriterEl.textContent = currentRole.substring(0, charIndex - 1);
        charIndex--;

        if (charIndex === 0) {
          isDeleting = false;
          roleIndex = (roleIndex + 1) % roles.length;
          typingSpeed = 300;
        } else {
          typingSpeed = 40;
        }
      }

      setTimeout(typewrite, typingSpeed);
    }
    setTimeout(typewrite, 1800);
  }

  
  function positionSkillNodes() {
    const container = document.querySelector('.skills-orbit-container');
    if (!container) return;

    const nodes = container.querySelectorAll('.skill-node');
    if (nodes.length === 0) return;

    const containerRect = container.getBoundingClientRect();
    const centerX = containerRect.width / 2;
    const centerY = containerRect.height / 2;
    const innerCount = Math.ceil(nodes.length / 2);
    const outerCount = nodes.length - innerCount;

    const innerRadius = Math.min(containerRect.width, containerRect.height) * 0.25;
    const outerRadius = Math.min(containerRect.width, containerRect.height) * 0.40;

    nodes.forEach((node, i) => {
      let angle, radius;

      if (i < innerCount) {
        angle = (i / innerCount) * Math.PI * 2 - Math.PI / 2;
        radius = innerRadius;
      } else {
        const outerIndex = i - innerCount;
        angle = (outerIndex / outerCount) * Math.PI * 2 - Math.PI / 4;
        radius = outerRadius;
      }

      const x = centerX + Math.cos(angle) * radius - 28;
      const y = centerY + Math.sin(angle) * radius - 28;

      node.style.left = `${x}px`;
      node.style.top = `${y}px`;
    });
  }
  positionSkillNodes();
  window.addEventListener('resize', () => {
    positionSkillNodes();
  });

  
  if (hasGSAP && hasScrollTrigger) {
    const skillNodes = document.querySelectorAll('.skill-node');

    skillNodes.forEach((node, i) => {
      gsap.to(node, {
        y: `${(i % 2 === 0 ? -1 : 1) * (8 + Math.random() * 8)}`,
        x: `${(i % 3 === 0 ? -1 : 1) * (4 + Math.random() * 4)}`,
        duration: 3 + Math.random() * 2,
        ease: 'sine.inOut',
        repeat: -1,
        yoyo: true,
        delay: i * 0.2,
      });
      gsap.fromTo(node, {
        opacity: 0,
        scale: 0.5,
      }, {
        opacity: 1,
        scale: 1,
        duration: 0.6,
        delay: i * 0.08,
        ease: 'back.out(1.7)',
        scrollTrigger: {
          trigger: '#skills',
          start: 'top 70%',
          toggleActions: 'play none none none',
        }
      });
    });
    const hub = document.querySelector('.skills-center-hub');
    if (hub) {
      gsap.fromTo(hub, {
        opacity: 0,
        scale: 0,
      }, {
        opacity: 1,
        scale: 1,
        duration: 0.8,
        ease: 'elastic.out(1, 0.5)',
        scrollTrigger: {
          trigger: '#skills',
          start: 'top 70%',
          toggleActions: 'play none none none',
        }
      });
    }
  }

  
  function animateCounters() {
    const counters = document.querySelectorAll('.stat-number');

    counters.forEach(counter => {
      const target = parseInt(counter.getAttribute('data-target')) || 0;
      const duration = 2000;
      const startTime = performance.now();

      function updateCounter(currentTime) {
        const elapsed = currentTime - startTime;
        const progress = Math.min(elapsed / duration, 1);
        const eased = 1 - Math.pow(1 - progress, 3);
        const current = Math.round(eased * target);

        counter.textContent = current;

        if (progress < 1) {
          requestAnimationFrame(updateCounter);
        }
      }

      requestAnimationFrame(updateCounter);
    });
  }


  const aboutSection = document.getElementById('about');
  if (aboutSection) {
    const counterObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          animateCounters();
          counterObserver.disconnect();
        }
      });
    }, { threshold: 0.3 });

    counterObserver.observe(aboutSection);
  }

  if (hasGSAP && hasScrollTrigger) {
    const timelineLine = document.querySelector('.timeline-line');
    if (timelineLine) {
      gsap.fromTo(timelineLine, {
        scaleX: 0,
        transformOrigin: 'left center',
      }, {
        scaleX: 1,
        duration: 1.5,
        ease: 'power2.out',
        scrollTrigger: {
          trigger: '#experience',
          start: 'top 70%',
          toggleActions: 'play none none none',
        }
      });
    }
  }

  
  if (hasGSAP) {
    const projectCards = document.querySelectorAll('.project-card');
    projectCards.forEach(card => {
      card.addEventListener('mouseenter', () => {
        gsap.to(card, {
          y: -8,
          duration: 0.3,
          ease: 'power2.out',
        });
      });

      card.addEventListener('mouseleave', () => {
        gsap.to(card, {
          y: 0,
          duration: 0.3,
          ease: 'power2.out',
        });
      });
    });
  }

  
  if (hasGSAP && hasScrollTrigger) {
    const aboutPhoto = document.querySelector('.about-photo-wrapper');
    if (aboutPhoto) {
      gsap.fromTo(aboutPhoto, {
        opacity: 0,
        x: -50,
      }, {
        opacity: 1,
        x: 0,
        duration: 1,
        ease: 'power3.out',
        scrollTrigger: {
          trigger: '#about',
          start: 'top 70%',
          toggleActions: 'play none none none',
        }
      });
    }

    
    const contactBadge = document.querySelector('.contact-badge');
    if (contactBadge) {
      gsap.fromTo(contactBadge, {
        opacity: 0,
        rotationY: 15,
      }, {
        opacity: 1,
        rotationY: 0,
        duration: 1,
        ease: 'power3.out',
        scrollTrigger: {
          trigger: '#contact',
          start: 'top 70%',
          toggleActions: 'play none none none',
        }
      });
    }
  }
});

