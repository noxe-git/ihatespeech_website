import GLightbox from 'glightbox';

// Handle background video actions
document.addEventListener('DOMContentLoaded', function() {
  var video = document.getElementById('bg-video');
  video.play(); 

  // Initialize GLightbox for event images
  const lightbox = GLightbox({
      selector: '.event-image'
  });

  // Gallery images animation on load
  const galleryImages = document.querySelectorAll('.gallery ul li img');
  galleryImages.forEach((img, index) => {
    img.style.opacity = '0';
    img.style.transform = 'scale(0.85)';
    
    setTimeout(() => {
      img.classList.add('loaded');
    }, index * 100); // Stagger animation
  });

  // Add parallax effect to about-me section on scroll
  const aboutMeImage = document.querySelector('section.about-me img');
  if (aboutMeImage) {
    window.addEventListener('scroll', function() {
      const scrollPosition = window.pageYOffset;
      const speed = 0.5;
      aboutMeImage.style.transform = `translateY(${scrollPosition * speed}px)`;
    });
  }

  // Gallery image hover effect with sound feedback
  galleryImages.forEach(img => {
    img.addEventListener('mouseenter', function() {
      // Add subtle scale animation on hover
      this.style.animationPlayState = 'running';
    });
    
    img.addEventListener('mouseleave', function() {
      this.style.animationPlayState = 'paused';
    });
  });

  // Animate text in about-me section
  const aboutMeText = document.querySelectorAll('section.about-me p');
  const observerOptions = {
    threshold: 0.3,
    rootMargin: '0px 0px -50px 0px'
  };

  const observer = new IntersectionObserver(function(entries) {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.style.opacity = '1';
        entry.target.style.animation = 'slideInFromLeft 0.6s ease-out';
        observer.unobserve(entry.target);
      }
    });
  }, observerOptions);

  aboutMeText.forEach(text => {
    text.style.opacity = '0';
    observer.observe(text);
  });
});


document.addEventListener('DOMContentLoaded', function() {
    const galleryImages = document.querySelectorAll('. gallery-item img');
    
    // Lazy loading animation
    const observer = new IntersectionObserver((entries) => {
        entries. forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('loaded');
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1 });
    
    galleryImages. forEach(img => {
        observer.observe(img);
    });
    
    // Lightbox для перегляду фото
    galleryImages.forEach(img => {
        img.addEventListener('click', function() {
            const lightbox = document.createElement('div');
            lightbox.className = 'lightbox';
            lightbox.innerHTML = `
                <div class="lightbox-content">
                    <img src="${this.src}" alt="${this.alt}">
                    <span class="close">&times;</span>
                    <p class="caption">${this.dataset.caption}</p>
                </div>
            `;
            document.body.appendChild(lightbox);
            
            lightbox.addEventListener('click', () => lightbox.remove());
        });
    });
});

// Scroll progress indicator
document.addEventListener('DOMContentLoaded', function() {
  const progressBar = document.querySelector('.scroll-progress');
  if (!progressBar) return;

  const updateProgress = () => {
    const scrollTop = window.scrollY;
    const scrollable = document.documentElement.scrollHeight - document.documentElement.clientHeight;
    const progress = scrollable > 0 ? (scrollTop / scrollable) * 100 : 0;
    progressBar.style.width = `${progress}%`;
  };

  updateProgress();
  window.addEventListener('scroll', updateProgress, { passive: true });
  window.addEventListener('resize', updateProgress);
});

